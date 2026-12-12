"""Phien giam sat: bat dau / ket thuc / liet ke / chi tiet."""
from __future__ import annotations

from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, Query, Request, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from ..core.security import get_current_user, scope_user_id
from ..database import get_db
from ..models import Event, MonitorSession, User
from ..schemas import Page, SessionOut, SessionStartIn

router = APIRouter(prefix="/api/sessions", tags=["sessions"])


def _out(s: MonitorSession, user_name: str | None, counts: dict[str, int] | None = None) -> SessionOut:
    o = SessionOut.model_validate(s)
    o.user_name = user_name
    counts = counts or {}
    o.event_counts, o.event_count = counts, sum(counts.values())
    if s.ended_at:
        o.duration_seconds = round((s.ended_at - s.started_at).total_seconds(), 1)
    return o


def _owned(db: Session, session_id: int, current: User) -> MonitorSession:
    s = db.get(MonitorSession, session_id)
    if s is None or (current.role != "admin" and s.user_id != current.id):
        # 404 thay vi 403 de khong lo phien cua nguoi khac co ton tai
        raise HTTPException(status.HTTP_404_NOT_FOUND, f"Khong tim thay phien {session_id}")
    return s


def _event_counts(db: Session, ids: list[int]) -> dict[int, dict[str, int]]:
    out: dict[int, dict[str, int]] = {}
    if ids:
        for sid, t, n in db.execute(select(Event.session_id, Event.type, func.count())
                                    .where(Event.session_id.in_(ids)).group_by(Event.session_id, Event.type)):
            out.setdefault(sid, {})[t] = n
    return out


@router.post("/start", response_model=SessionOut, status_code=status.HTTP_201_CREATED)
def start_session(body: SessionStartIn | None = None, current: User = Depends(get_current_user),
                  db: Session = Depends(get_db)):
    """Mo phien moi cho tai khoan dang dang nhap. (WebSocket /ws/monitor cung tu mo phien neu
    khong truyen session_id.)"""
    s = MonitorSession(user_id=current.id, kind=(body.kind if body else "monitor"))
    db.add(s)
    db.commit()
    db.refresh(s)
    return _out(s, current.name)


@router.post("/{session_id}/end", response_model=SessionOut)
def end_session(session_id: int, request: Request, current: User = Depends(get_current_user),
                db: Session = Depends(get_db)):
    s = _owned(db, session_id, current)
    if session_id in request.app.state.live_sessions:
        raise HTTPException(status.HTTP_409_CONFLICT,
                            "Phien dang duoc giam sat qua WebSocket; gui lenh 'stop' hoac ngat ket noi de ket thuc")
    if s.ended_at is None:
        s.ended_at = datetime.now(timezone.utc)
        db.commit()
    return _out(s, s.user.name, _event_counts(db, [s.id]).get(s.id))


@router.get("", response_model=Page[SessionOut])
def list_sessions(user_id: int | None = None, kind: str | None = None,
                  active: bool | None = Query(None, description="true: dang mo; false: da ket thuc"),
                  limit: int = Query(20, ge=1, le=200), offset: int = Query(0, ge=0),
                  current: User = Depends(get_current_user), db: Session = Depends(get_db)):
    uid = scope_user_id(current, user_id)
    conds = []
    if uid is not None:
        conds.append(MonitorSession.user_id == uid)
    if kind:
        conds.append(MonitorSession.kind == kind)
    if active is not None:
        conds.append(MonitorSession.ended_at.is_(None) if active else MonitorSession.ended_at.is_not(None))
    total = db.scalar(select(func.count()).select_from(MonitorSession).where(*conds))
    rows = db.execute(select(MonitorSession, User.name).join(User).where(*conds)
                      .order_by(MonitorSession.started_at.desc()).limit(limit).offset(offset)).all()
    counts = _event_counts(db, [s.id for s, _ in rows])
    return Page[SessionOut](items=[_out(s, nm, counts.get(s.id)) for s, nm in rows],
                            total=total, limit=limit, offset=offset)


@router.get("/{session_id}", response_model=SessionOut)
def get_session(session_id: int, current: User = Depends(get_current_user), db: Session = Depends(get_db)):
    s = _owned(db, session_id, current)
    return _out(s, s.user.name, _event_counts(db, [s.id]).get(s.id))
