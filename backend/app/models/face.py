from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

import numpy as np
from sqlalchemy import DateTime, ForeignKey, LargeBinary, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..database import Base

if TYPE_CHECKING:
    from .user import User

EMBEDDING_DIM = 128


class Face(Base):
    """'Dau van mat' SFace: 128 so float32 luu dang BYTEA (512 byte), giong cot BLOB cua SQLite cu."""
    __tablename__ = "faces"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    embedding: Mapped[bytes] = mapped_column(LargeBinary, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())

    user: Mapped["User"] = relationship(back_populates="faces")

    @staticmethod
    def pack(vec) -> bytes:
        arr = np.asarray(vec, dtype=np.float32).reshape(-1)
        if arr.shape[0] != EMBEDDING_DIM:
            raise ValueError(f"Embedding phai co {EMBEDDING_DIM} chieu, nhan {arr.shape[0]}")
        return arr.tobytes()

    def vector(self) -> np.ndarray:
        return np.frombuffer(self.embedding, dtype=np.float32)
