"""Dieu phoi lop loi AI cho moi truong web (thay cho vong lap chinh cua app.py desktop).

MonitorPipeline: 1 phien giam sat (1 ket noi WebSocket). Goi dung trinh tu cua app.py:
    FaceTracker.landmarks -> raw_features -> normalize(baseline) -> Detector.update / no_face
    + FaceID moi FACEID_INTERVAL giay khi nhin gan thang (|yaw| < 0.2, giong app.py)
    + quy tac ghi su kien cua app.py: muc tang hoac doi loai; 'yawn' toi da 1 lan / 5 giay.
Khong co am thanh / ve hinh: client (trinh duyet) tu phat beep, giong noi va ve overlay tu JSON.

ImageAnalyzer: xu ly loat anh cho REST (dang ky khuon mat, hieu chinh baseline).

Moi ham o day DONG BO va ton CPU -> lop API/WS goi qua run_in_executor / threadpool.
"""
from __future__ import annotations

import collections
import logging
import math
import threading
import time
from dataclasses import dataclass
from types import SimpleNamespace

import cv2
import numpy as np

from . import detector as D
from . import face_id as FID
from . import features as F
from .ml_adapter import MLRegistry

log = logging.getLogger(__name__)

STATE_KEYS = {D.NO_FACE: "khong_thay_mat", D.ALERT: "tinh_tao", D.DROWSY: "buon_ngu",
              D.YAWN: "ngap", D.AWAY: "nhin_cho_khac"}
MOUTH_CONTOUR = [61, 185, 40, 39, 37, 0, 267, 269, 270, 409, 291, 375, 321, 405, 314, 17, 84, 181, 91, 146]
YAWN_EVENT_COOLDOWN = 5.0     # app.py: su kien ngap ghi toi da 1 lan / 5 giay
FACEID_MAX_YAW = 0.2          # app.py: chi nhan dien khi mat gan nhin thang
MIN_CALIB_FRAMES = 10         # features.run_calibration: can >= 10 frame co mat
MIN_ENROLL_SAMPLES = 8        # enroll.py: can >= 8 mau khuon mat


class CalibrationError(RuntimeError):
    pass


def _num(v, nd=4):
    """float -> lam tron; NaN/inf -> None (JSON khong bieu dien duoc NaN)."""
    if v is None:
        return None
    v = float(v)
    return round(v, nd) if math.isfinite(v) else None


def decode_image(data: bytes, max_bytes: int, max_side: int) -> np.ndarray:
    """JPEG/PNG bytes -> anh BGR (thu nho neu canh dai qua max_side). Nem ValueError neu hong."""
    if not data:
        raise ValueError("Anh rong")
    if len(data) > max_bytes:
        raise ValueError(f"Anh qua lon ({len(data)} byte > {max_bytes})")
    img = cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_COLOR)
    if img is None:
        raise ValueError("Khong giai ma duoc anh (can JPEG/PNG hop le)")
    h, w = img.shape[:2]
    if max(h, w) > max_side:
        s = max_side / max(h, w)
        img = cv2.resize(img, (int(w * s), int(h * s)), interpolation=cv2.INTER_AREA)
    return img


def geometry(pts, shape) -> dict | None:
    """Toa do da chuan hoa 0..1 de client ve khung mat / vien mat / mieng len <canvas>."""
    if pts is None:
        return None
    h, w = shape[:2]
    p = pts[:, :2] / np.array([w, h], dtype=float)
    x, y, bw, bh = FID.face_box(pts, shape)
    g = {"face_box": [_num(x / w), _num(y / h), _num(bw / w), _num(bh / h)],
         "left_eye": np.round(p[FID.L_EYE_CONTOUR], 4).tolist(),
         "right_eye": np.round(p[FID.R_EYE_CONTOUR], 4).tolist(),
         "mouth": np.round(p[MOUTH_CONTOUR], 4).tolist()}
    if len(pts) >= 478:
        g["iris"] = np.round(p[[468, 473]], 4).tolist()
    return g


@dataclass
class AlertEvent:
    type: str
    level: int
    score: float
    t: float

    def as_dict(self) -> dict:
        return {"type": self.type, "level": self.level, "score": round(self.score, 4), "t": self.t}


class MonitorPipeline:
    def __init__(self, registry: MLRegistry, detector_cfg: dict, baseline: dict | None,
                 gallery: dict[str, np.ndarray], expected_name: str, faceid: FID.FaceID | None,
                 calibration_seconds: float, faceid_interval: float):
        self.registry = registry
        self.cfg = SimpleNamespace(**detector_cfg)
        mode, model = registry.state.detector_args()
        self.det = D.Detector(mode, model, self.cfg)
        self.tracker = F.FaceTracker()
        self.faceid, self.gallery, self.expected_name = faceid, gallery, expected_name
        self.calibration_seconds, self.faceid_interval = calibration_seconds, faceid_interval

        self.baseline = baseline
        self.phase = "monitoring" if baseline else "calibrating"
        self._calib_raws: list = []
        self._calib_t0: float | None = None

        self.level, self.cur_etype = 0, "drowsy"
        self.last_yawn_event = 0.0
        self.last_id = 0.0
        self.name_votes: collections.deque = collections.deque(maxlen=5)   # giong app.py
        self.seen_name: str | None = None
        self.seen_score = 0.0
        self.last_now: float | None = None
        self.fps = 0.0
        self.frames = 0
        self.state_seconds: collections.Counter = collections.Counter()
        self.event_counts: collections.Counter = collections.Counter()

    # ── Dieu khien ──
    def recalibrate(self) -> None:
        self.phase, self._calib_raws, self._calib_t0 = "calibrating", [], None
        self.det.reset()
        self.level = 0

    def close(self) -> None:
        self.tracker.close()

    # ── Xu ly 1 frame ──
    def process(self, frame: np.ndarray, now: float) -> dict:
        t0 = time.perf_counter()
        pts = self.tracker.landmarks(frame)
        extras = dict(self.tracker.extras)
        raw = F.raw_features(pts, extras) if pts is not None else None
        identity = self._identify(frame, pts, raw, now)
        if self.phase == "calibrating":
            out = self._calibrate_step(raw, now)
        else:
            out = self._monitor_step(frame, pts, raw, now)
        out.update(geometry=geometry(pts, frame.shape), identity=identity,
                   latency_ms=round((time.perf_counter() - t0) * 1000, 1),
                   frame_size=[int(frame.shape[1]), int(frame.shape[0])])
        return out

    def _identify(self, frame, pts, raw, now) -> dict | None:
        """FaceID dinh ky (app.py): moi faceid_interval giay, chi khi |yaw| < 0.2; lam muot 5 lan."""
        if self.faceid is None or not self.gallery:
            return None
        if pts is not None and now - self.last_id > self.faceid_interval and abs(raw[4]) < FACEID_MAX_YAW:
            self.last_id = now
            nm, self.seen_score = FID.FaceID.identify(self.faceid.embed(frame, pts), self.gallery)
            self.name_votes.append(nm)
            self.seen_name = collections.Counter(self.name_votes).most_common(1)[0][0]
        if not self.name_votes:
            return None
        return {"name": self.seen_name, "score": _num(self.seen_score, 3),
                "match": self.seen_name == self.expected_name}

    def _calibrate_step(self, raw, now) -> dict:
        self._calib_t0 = self._calib_t0 or now
        elapsed = now - self._calib_t0
        if raw is not None:
            self._calib_raws.append(raw)
        out = {"type": "calibration", "phase": "calibrating", "face": raw is not None,
               "progress": _num(min(1.0, elapsed / self.calibration_seconds), 3),
               "frames_ok": len(self._calib_raws)}
        if elapsed >= self.calibration_seconds and len(self._calib_raws) >= MIN_CALIB_FRAMES:
            self.baseline = {k: float(v) for k, v in F.calibrate_from(self._calib_raws).items()}
            self.phase = "monitoring"
            self.det.reset()
            out.update(phase="monitoring", progress=1.0, baseline=self.baseline)
        elif elapsed >= self.calibration_seconds * 3:
            n = len(self._calib_raws)
            self._calib_raws, self._calib_t0 = [], None
            raise CalibrationError(f"Hieu chinh that bai: chi thay khuon mat o {n} frame "
                                   f"(can >= {MIN_CALIB_FRAMES}). Kiem tra anh sang, nhin thang camera.")
        return out

    def _monitor_step(self, frame, pts, raw, now) -> dict:
        dt = 0.0 if self.last_now is None else max(0.0, now - self.last_now)
        if dt > 0:
            self.fps = 1 / dt if self.fps == 0 else 0.85 * self.fps + 0.15 / dt
        self.last_now = now
        self.frames += 1

        metrics = expression = None
        if pts is None:
            r = self.det.no_face(now)
        else:
            n = F.normalize(raw, self.baseline)
            r = self.det.update(n, now)
            dn = self.det.disp_n
            metrics = {"blink": _num(dn[5]), "jaw": _num(dn[6]), "mar": _num(dn[1]),
                       "pitch": _num(dn[2]), "yaw": _num(dn[4]), "yaw_deg": _num(dn[4] * 100, 1),
                       "roll_deg": _num(raw[3], 1), "ear": _num(raw[0]), "ear_norm": _num(n[0])}
            clf = self.registry.expression.classifier
            if clf is not None:
                x, y, w, h = [int(v) for v in FID.face_box(pts, frame.shape)]
                if w >= 16 and h >= 16:
                    expression = clf.predict(frame[y:y + h, x:x + w]).as_dict()

        status, level, etype = r["status"], r["level"], r["etype"]
        self.state_seconds[STATE_KEYS[status]] += min(dt, 1.0)

        # Quy tac ghi su kien cua app.py
        event = None
        if level > self.level or (level and etype != self.cur_etype):
            if etype != "yawn" or now - self.last_yawn_event > YAWN_EVENT_COOLDOWN:
                if etype == "yawn":
                    self.last_yawn_event = now
                event = AlertEvent(etype, int(level), float(r["conf"]), now)
                self.event_counts[etype] += 1
        self.level, self.cur_etype = level, etype

        return {"type": "result", "phase": "monitoring", "face": pts is not None,
                "status": STATE_KEYS[status], "raw_status": STATE_KEYS[r["raw_status"]],
                "level": int(level), "alert_type": etype if level else None,
                "confidence": _num(r["conf"], 3), "eyes_closed": bool(r["closed"]),
                "yawning": bool(r["yawn"]), "metrics": metrics, "expression": expression,
                "fps": _num(self.fps, 1), "event": event.as_dict() if event else None}

    def summary(self) -> dict:
        return {"frames": self.frames, "avg_fps": _num(self.fps, 1),
                "state_seconds": {k: round(v, 2) for k, v in self.state_seconds.items()},
                "event_counts": dict(self.event_counts)}


class ImageAnalyzer:
    """Xu ly loat anh cho REST (dang ky khuon mat / hieu chinh). Dung chung, co khoa."""

    def __init__(self, sface_path: str):
        self._lock = threading.Lock()
        self._tracker: F.FaceTracker | None = None
        self._sface_path = sface_path
        self._faceid: FID.FaceID | None = None

    def _ensure(self, need_faceid: bool):
        if self._tracker is None:
            self._tracker = F.FaceTracker()
        if need_faceid and self._faceid is None:
            self._faceid = FID.FaceID(self._sface_path)   # nem loi neu khong tai duoc model

    def embeddings(self, images: list[np.ndarray]) -> tuple[list[np.ndarray], int]:
        """-> (danh sach embedding 128-D, so anh khong thay mat)."""
        with self._lock:
            self._ensure(need_faceid=True)
            embs, miss = [], 0
            for img in images:
                pts = self._tracker.landmarks(img)
                if pts is None:
                    miss += 1
                    continue
                embs.append(self._faceid.embed(img, pts))
            return embs, miss

    def baseline(self, images: list[np.ndarray]) -> tuple[dict, int]:
        """-> (baseline {ear, pitch, blink}, so anh co mat). Nem CalibrationError neu < 10 anh co mat."""
        with self._lock:
            self._ensure(need_faceid=False)
            raws = []
            for img in images:
                pts = self._tracker.landmarks(img)
                if pts is not None:
                    raws.append(F.raw_features(pts, self._tracker.extras))
            if len(raws) < MIN_CALIB_FRAMES:
                raise CalibrationError(f"Chi thay khuon mat o {len(raws)}/{len(images)} anh "
                                       f"(can >= {MIN_CALIB_FRAMES}). Kiem tra anh sang/camera.")
            return {k: float(v) for k, v in F.calibrate_from(raws).items()}, len(raws)
