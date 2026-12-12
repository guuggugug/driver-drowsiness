"""WebSocket giam sat real-time:   ws://<host>/ws/monitor?token=<jwt>[&session_id=<id>]

Xac thuc
  Token duoc kiem tra TRUOC khi chap nhan ket noi (chua cap phat MediaPipe / phien nao). Token
  sai / het han -> dong voi ma 1008 (policy violation). Vi trinh duyet khong doc duoc ly do neu
  bi tu choi o buoc bat tay HTTP, server chi accept() de gui goi 'error' + ma dong 1008 roi dong
  ngay. Phien giam sat luon gan voi user_id cua token va nap san baseline cua user do.

Giao thuc
  client -> server : binary = 1 frame JPEG;  text = {"type": "calibrate" | "stop" | "ping"}
  server -> client : hello | calibration | result | pong | warning | error | ended  (JSON)

Hieu nang (khong nghen event loop)
  - Moi ket noi co 1 ThreadPoolExecutor(max_workers=1) rieng chay MediaPipe/OpenCV/SFace/model
    (MediaPipe khong an toan khi dung chung luong) -> run_in_executor.
  - Doc socket va xu ly frame la 2 task; chi giu frame MOI NHAT, frame cu bi bo neu khong kip.
  - Ghi PostgreSQL qua hang doi + task rieng (asyncio.to_thread): xu ly frame khong cho DB.
"""
from __future__ import annotations

import asyncio
import json
import logging
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

import numpy as np
from fastapi import APIRouter, HTTPException, Query, WebSocket, WebSocketDisconnect
from pydantic import ValidationError
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError

from ..api.common import user_out
from ..config import detector_defaults, settings
from ..core import face_id as FID
from ..core.pipeline import CalibrationError, MonitorPipeline, decode_image
from ..core.security import TokenError, user_from_token
from ..database import SessionLocal, db_state, ensure_ready, mark_unavailable
from ..models import BASE_VER, Event, Face, MonitorSession, User
from ..schemas import WSClientMessage, WSError, WSHello

router = APIRouter()
log = logging.getLogger(__name__)

CLOSE_POLICY = 1008          # token khong hop le (theo CLAUDE.md)
CLOSE_TRY_AGAIN = 1013       # server qua tai / CSDL chua san sang
CLOSE_NOT_FOUND = 4404       # phien khong ton tai / khong thuoc ve user
CLOSE_IN_USE = 4409          # phien dang mo o ket noi khac
STATS_FLUSH_SECONDS = 10.0
MAX_CONSECUTIVE_ERRORS = 30


class Reject(Exception):
    def __init__(self, code: int, err: str, msg: str):
        super().__init__(msg)
        self.code, self.err, self.msg = code, err, msg


# ─── Thao tac CSDL (dong bo -> asyncio.to_thread) ────────────────────────────
def _prepare(token: str | None, session_id: int | None, live: dict) -> dict:
    """Xac thuc + mo/tao phien + nap baseline & thu vien khuon mat. Nem Reject neu tu choi."""
    if not token:
        raise Reject(CLOSE_POLICY, "unauthorized", "Thieu token (?token=<access_token>)")
    try:
        ensure_ready()
    except HTTPException as exc:
        raise Reject(CLOSE_TRY_AGAIN, "db_unavailable", str(exc.detail)) from exc
    with SessionLocal() as db:
        try:
            user = user_from_token(db, token)
        except TokenError as exc:
            raise Reject(CLOSE_POLICY, "unauthorized", str(exc)) from exc
        if len(live) >= settings.max_live_streams:
            raise Reject(CLOSE_TRY_AGAIN, "server_busy",
                         f"Server dang xu ly toi da {settings.max_live_streams} camera, thu lai sau")
        if session_id is not None:
            s = db.get(MonitorSession, session_id)
            if s is None or s.user_id != user.id:
                raise Reject(CLOSE_NOT_FOUND, "session_not_found", f"Khong tim thay phien {session_id} cua ban")
            if s.ended_at is not None:
                raise Reject(CLOSE_NOT_FOUND, "session_ended", f"Phien {session_id} da ket thuc")
            if session_id in live:
                raise Reject(CLOSE_IN_USE, "session_in_use", f"Phien {session_id} dang mo o ket noi khac")
        else:
            s = MonitorSession(user_id=user.id, kind="monitor")
            db.add(s)
            db.commit()
        gallery: dict[str, list] = {}
        for name, blob in db.execute(select(User.name, Face.embedding).join(Face, Face.user_id == User.id)):
            gallery.setdefault(name, []).append(np.frombuffer(blob, dtype=np.float32))
        return {"user_id": user.id, "user_name": user.name, "user": user_out(db, user),
                "baseline": user.baseline(), "session_id": s.id,
                "gallery": {k: np.stack(v) for k, v in gallery.items()}}


def _save_event(session_id: int, ev: dict) -> None:
    with SessionLocal() as db:
        db.add(Event(session_id=session_id, type=ev["type"], level=ev["level"], score=ev["score"],
                     timestamp=datetime.fromtimestamp(ev["t"], timezone.utc)))
        db.commit()


def _save_baseline(user_id: int, base: dict) -> None:
    with SessionLocal() as db:
        u = db.get(User, user_id)
        if u is not None:
            u.base_ear, u.base_pitch, u.base_blink, u.base_ver = base["ear"], base["pitch"], base["blink"], BASE_VER
            db.commit()


def _save_stats(session_id: int, stats: dict, end: bool) -> None:
    with SessionLocal() as db:
        s = db.get(MonitorSession, session_id)
        if s is None:
            return
        s.stats = stats
        if end and s.ended_at is None:
            s.ended_at = datetime.now(timezone.utc)
        db.commit()


# ─── Endpoint ────────────────────────────────────────────────────────────────
@router.websocket("/ws/monitor")
async def ws_monitor(ws: WebSocket, token: str | None = Query(None), session_id: int | None = Query(None)):
    app = ws.app
    live: dict = app.state.live_sessions

    # 1) Xac thuc TRUOC khi accept
    try:
        ctx = await asyncio.to_thread(_prepare, token, session_id, live)
    except Reject as rej:
        log.warning("Tu choi WebSocket (%s): %s", rej.err, rej.msg)
        await ws.accept()   # chi de trinh duyet nhan duoc ly do + ma dong
        await ws.send_text(WSError(code=rej.err, message=rej.msg, fatal=True).model_dump_json())
        await ws.close(code=rej.code, reason=rej.err)
        return
    except SQLAlchemyError as exc:
        mark_unavailable(exc)
        log.error("Loi CSDL khi mo WebSocket: %s", exc)
        await ws.accept()
        await ws.send_text(WSError(code="db_unavailable", message=db_state.error or str(exc), fatal=True).model_dump_json())
        await ws.close(code=CLOSE_TRY_AGAIN, reason="db_unavailable")
        return

    sid, uid = ctx["session_id"], ctx["user_id"]
    live[sid] = {"user_id": uid, "since": time.time()}
    await ws.accept()
    log.info("WS mo: phien %s, tai xe %s", sid, ctx["user_name"])

    executor = ThreadPoolExecutor(max_workers=1, thread_name_prefix=f"cv-{sid}")
    loop = asyncio.get_running_loop()
    run_cv = lambda fn, *a: loop.run_in_executor(executor, fn, *a)  # noqa: E731

    async def send(payload: dict) -> bool:
        try:
            await ws.send_text(json.dumps(payload, ensure_ascii=False))
            return True
        except (WebSocketDisconnect, RuntimeError):
            return False

    # 2) Hang doi ghi CSDL bat dong bo
    db_queue: asyncio.Queue = asyncio.Queue()
    db_warned = False

    async def db_writer():
        nonlocal db_warned
        while True:
            item = await db_queue.get()
            if item is None:
                return
            fn, args = item
            try:
                await asyncio.to_thread(fn, *args)
            except SQLAlchemyError as exc:
                mark_unavailable(exc)
                log.error("Ghi CSDL that bai (phien %s, %s): %s", sid, fn.__name__, exc)
                if not db_warned:
                    db_warned = True
                    await send({"type": "warning", "code": "db_write_failed",
                                "message": f"Khong luu duoc vao PostgreSQL ({db_state.error}); giam sat van tiep tuc"})

    pipe: MonitorPipeline | None = None
    stop_requested = False
    writer = asyncio.create_task(db_writer())
    try:
        def build_pipeline():
            faceid = None
            if ctx["gallery"]:
                faceid = FID.try_load(str(settings.sface_model_path))
            return MonitorPipeline(app.state.ml, detector_defaults(), ctx["baseline"], ctx["gallery"],
                                   ctx["user_name"], faceid, settings.calibration_seconds,
                                   settings.faceid_interval)
        try:
            pipe = await run_cv(build_pipeline)
        except Exception as exc:
            log.exception("Khong khoi tao duoc pipeline nhan dien (phien %s)", sid)
            await send(WSError(code="pipeline_init_failed", message=f"Khong khoi tao duoc MediaPipe: {exc}",
                               fatal=True).model_dump())
            await ws.close(code=1011)
            return

        await send(WSHello(session_id=sid, user=ctx["user"], phase=pipe.phase,
                           calibration_seconds=settings.calibration_seconds,
                           faceid_enabled=pipe.faceid is not None, ai=app.state.ml.info()).model_dump(mode="json"))

        latest = {"frame": None, "t": 0.0, "dropped": 0}
        frame_ready = asyncio.Event()

        async def reader():
            nonlocal stop_requested
            while True:
                msg = await ws.receive()
                if msg["type"] == "websocket.disconnect":
                    raise WebSocketDisconnect(msg.get("code", 1000))
                if msg.get("bytes") is not None:
                    if latest["frame"] is not None:
                        latest["dropped"] += 1
                    latest["frame"], latest["t"] = msg["bytes"], time.time()
                    frame_ready.set()
                    continue
                try:
                    cmd = WSClientMessage.model_validate(json.loads(msg.get("text") or ""))
                except (json.JSONDecodeError, ValidationError) as exc:
                    await send(WSError(code="bad_message", message=f"Tin nhan khong hop le: {exc}").model_dump())
                    continue
                if cmd.type == "ping":
                    await send({"type": "pong", "t": time.time()})
                elif cmd.type == "calibrate":
                    await run_cv(pipe.recalibrate)
                    await send({"type": "calibration", "phase": "calibrating", "progress": 0.0,
                                "frames_ok": 0, "face": False, "geometry": None, "identity": None})
                elif cmd.type == "stop":
                    stop_requested = True
                    return

        async def processor():
            errors, last_flush, stall_warned = 0, time.monotonic(), False
            while True:
                try:
                    await asyncio.wait_for(frame_ready.wait(), timeout=settings.stall_seconds)
                except asyncio.TimeoutError:
                    if not stall_warned:   # camera phia trinh duyet bi ngat / tab bi an
                        stall_warned = True
                        await send({"type": "warning", "code": "no_frames",
                                    "message": f"Khong nhan duoc hinh anh trong {settings.stall_seconds:.0f} giay"})
                    continue
                stall_warned = False
                frame_ready.clear()
                data, t_recv = latest["frame"], latest["t"]
                latest["frame"] = None
                try:
                    frame = await run_cv(decode_image, data, settings.max_frame_bytes, settings.max_frame_side)
                    out = await run_cv(pipe.process, frame, t_recv)
                    errors = 0
                except ValueError as exc:
                    await send(WSError(code="bad_frame", message=str(exc)).model_dump())
                    continue
                except CalibrationError as exc:
                    await send(WSError(code="calibration_failed", message=str(exc)).model_dump())
                    continue
                except Exception as exc:
                    errors += 1
                    log.exception("Loi xu ly frame (phien %s)", sid)
                    fatal = errors >= MAX_CONSECUTIVE_ERRORS
                    await send(WSError(code="processing_error", message=f"{type(exc).__name__}: {exc}",
                                       fatal=fatal).model_dump())
                    if fatal:
                        return
                    continue
                out["session_id"] = sid
                out["dropped_frames"] = latest["dropped"]
                if not await send(out):
                    return
                if out.get("baseline"):                       # vua hieu chinh xong -> luu cho user
                    db_queue.put_nowait((_save_baseline, (uid, out["baseline"])))
                if out.get("event"):                          # canh bao moi -> luu events
                    db_queue.put_nowait((_save_event, (sid, out["event"])))
                if time.monotonic() - last_flush >= STATS_FLUSH_SECONDS:
                    last_flush = time.monotonic()
                    db_queue.put_nowait((_save_stats, (sid, pipe.summary(), False)))

        tasks = [asyncio.create_task(reader()), asyncio.create_task(processor())]
        done, pending = await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)
        for t in pending:
            t.cancel()
        await asyncio.gather(*pending, return_exceptions=True)
        for t in done:
            exc = t.exception()
            if exc and not isinstance(exc, WebSocketDisconnect):
                log.error("Task WebSocket loi (phien %s): %r", sid, exc)
    finally:
        live.pop(sid, None)
        # 3) Dong phien: luu thong ke cuoi + ended_at (ke ca khi mat ket noi dot ngot)
        summary = pipe.summary() if pipe is not None else {"frames": 0, "state_seconds": {}}
        db_queue.put_nowait((_save_stats, (sid, summary, True)))
        db_queue.put_nowait(None)
        try:
            await asyncio.wait_for(writer, timeout=10)
        except asyncio.TimeoutError:
            log.error("Het thoi gian ghi CSDL khi dong phien %s", sid)
        if stop_requested:
            await send({"type": "ended", "session_id": sid, "summary": summary})
            try:
                await ws.close(code=1000)
            except RuntimeError:
                pass
        if pipe is not None:
            await run_cv(pipe.close)
        executor.shutdown(wait=False)
        log.info("WS dong: phien %s (%s) %s", sid, "stop" if stop_requested else "ngat ket noi", summary)
