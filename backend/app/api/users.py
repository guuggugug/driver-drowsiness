"""Quan ly tai xe: danh sach, dang ky khuon mat (enroll), hieu chinh baseline (calibrate).

Cac endpoint la ham dong bo (def) -> FastAPI tu chay trong threadpool, khong chan event loop
trong luc MediaPipe / SFace xu ly anh.
"""
from __future__ import annotations

import base64
import binascii
import logging

import numpy as np
from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from ..config import settings
from ..core import face_id as FID
from ..core.pipeline import MIN_ENROLL_SAMPLES, CalibrationError, decode_image
from ..core.security import get_current_user
from ..database import get_db
from ..models import BASE_VER, Face, User
from ..schemas import CalibrateIn, CalibrateOut, EnrollIn, EnrollOut, UserOut
from .common import face_counts, user_out

router = APIRouter(prefix="/api/users", tags=["users"])
log = logging.getLogger(__name__)


def _target_user(db: Session, name: str, current: User) -> User:
    """Driver chi thao tac tren ho so cua chinh minh; admin thao tac tren moi ho so."""
    user = db.scalar(select(User).where(User.name == name))
    if user is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, f"Khong tim thay tai xe '{name}'")
    if current.role != "admin" and user.id != current.id:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Ban chi duoc cap nhat ho so cua chinh minh")
    return user


def _decode_images(items: list[str]) -> list[np.ndarray]:
    imgs = []
    for i, s in enumerate(items):
        b64 = s.split(",", 1)[1] if s.startswith("data:") else s
        try:
            data = base64.b64decode(b64, validate=True)
            imgs.append(decode_image(data, settings.max_frame_bytes, settings.max_frame_side))
        except (binascii.Error, ValueError) as exc:
            raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, f"Anh thu {i + 1} khong hop le: {exc}") from exc
    return imgs


@router.get("", response_model=list[UserOut])
def list_users(current: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """Admin: tat ca tai xe. Driver: chi ho so cua minh."""
    q = select(User).order_by(User.name)
    if current.role != "admin":
        q = q.where(User.id == current.id)
    users = db.scalars(q).all()
    counts = face_counts(db, [u.id for u in users])
    return [user_out(db, u, counts.get(u.id, 0)) for u in users]


@router.post("/{name}/enroll", response_model=EnrollOut)
def enroll(name: str, body: EnrollIn, request: Request,
           current: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """Dang ky khuon mat: nhan anh (da goc, ~10s) va/hoac embedding SFace 128 chieu. Can >= 8 mau."""
    user = _target_user(db, name, current)
    embs: list[np.ndarray] = []
    for i, e in enumerate(body.embeddings):
        v = np.asarray(e, dtype=np.float32)
        if v.shape != (128,) or not np.all(np.isfinite(v)):
            raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, f"Embedding thu {i + 1} phai la 128 so thuc")
        embs.append(v / (np.linalg.norm(v) + 1e-9))

    miss = 0
    if body.images:
        try:
            img_embs, miss = request.app.state.analyzer.embeddings(_decode_images(body.images))
        except (OSError, RuntimeError) as exc:   # khong tai / nap duoc model SFace
            log.exception("Loi model nhan dien khuon mat")
            raise HTTPException(status.HTTP_503_SERVICE_UNAVAILABLE, f"Model nhan dien khuon mat loi: {exc}") from exc
        embs.extend(img_embs)

    if len(embs) < MIN_ENROLL_SAMPLES:
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY,
                            f"Chi lay duoc {len(embs)} mau khuon mat (can >= {MIN_ENROLL_SAMPLES}); "
                            f"{miss} anh khong thay mat. Kiem tra anh sang/camera roi thu lai.")

    # Canh bao neu khuon mat nay giong mot tai xe khac (giong enroll.py)
    others = db.execute(select(User.name, Face.embedding).join(Face, Face.user_id == User.id)
                        .where(User.id != user.id)).all()
    gallery: dict[str, list] = {}
    for nm, blob in others:
        gallery.setdefault(nm, []).append(np.frombuffer(blob, dtype=np.float32))
    similar, sim, warning = None, None, None
    if gallery:
        mean = np.mean(embs, 0)
        mean /= np.linalg.norm(mean) + 1e-9
        similar, sim = FID.FaceID.identify(mean, {k: np.stack(v) for k, v in gallery.items()})
        if similar:
            warning = f"Khuon mat nay giong tai xe '{similar}' da dang ky (diem {sim:.2f})"

    if body.replace:
        db.execute(delete(Face).where(Face.user_id == user.id))
    db.add_all([Face(user_id=user.id, embedding=Face.pack(e)) for e in embs])
    db.commit()
    log.info("Dang ky %d mau khuon mat cho '%s' (replace=%s)", len(embs), user.name, body.replace)
    return EnrollOut(user=user_out(db, user), saved=len(embs), images_received=len(body.images),
                     images_without_face=miss, similar_to=similar,
                     similarity=round(sim, 4) if sim is not None else None, warning=warning)


@router.post("/{name}/calibrate", response_model=CalibrateOut)
def calibrate(name: str, body: CalibrateIn, request: Request,
              current: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """Hieu chinh: anh nhin thang, mat mo binh thuong (~8s). Luu baseline voi base_ver = 3."""
    user = _target_user(db, name, current)
    try:
        base, used = request.app.state.analyzer.baseline(_decode_images(body.images))
    except CalibrationError as exc:
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, str(exc)) from exc
    user.base_ear, user.base_pitch, user.base_blink = base["ear"], base["pitch"], base["blink"]
    user.base_ver = BASE_VER
    db.commit()
    log.info("Hieu chinh '%s' tu %d/%d anh: %s", user.name, used, len(body.images), base)
    return CalibrateOut(user=user_out(db, user), frames_used=used, images_received=len(body.images),
                        baseline=base)
