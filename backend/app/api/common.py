"""Ham dung chung cho cac router."""
from __future__ import annotations

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from ..models import Face, User
from ..schemas import UserOut


def face_counts(db: Session, user_ids: list[int]) -> dict[int, int]:
    if not user_ids:
        return {}
    rows = db.execute(select(Face.user_id, func.count()).where(Face.user_id.in_(user_ids))
                      .group_by(Face.user_id)).all()
    return {uid: n for uid, n in rows}


def user_out(db: Session, user: User, n_faces: int | None = None) -> UserOut:
    if n_faces is None:
        n_faces = face_counts(db, [user.id]).get(user.id, 0)
    out = UserOut.model_validate(user)
    out.is_calibrated = user.is_calibrated
    out.faces_count = n_faces
    out.has_face_enrolled = n_faces > 0
    return out
