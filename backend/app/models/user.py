from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, DateTime, Float, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..database import Base

if TYPE_CHECKING:
    from .face import Face
    from .session import MonitorSession

ROLES = ("driver", "admin")
BASE_VER = 3   # giong db.py ban desktop: baseline khac phien ban nay coi nhu chua hieu chinh


class User(Base):
    """Tai xe = tai khoan dang nhap. Gan lien ho so hieu chinh, khuon mat va lich su phien."""
    __tablename__ = "users"
    __table_args__ = (CheckConstraint("role IN ('driver', 'admin')", name="ck_users_role"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[str] = mapped_column(String(20), nullable=False, default="driver", server_default="driver")

    # Ho so hieu chinh (baseline) — y nghia giong bang users cua SQLite cu
    base_ear: Mapped[float | None] = mapped_column(Float)
    base_pitch: Mapped[float | None] = mapped_column(Float)
    base_blink: Mapped[float | None] = mapped_column(Float, default=0.0, server_default="0")
    base_ver: Mapped[int] = mapped_column(Integer, nullable=False, default=0, server_default="0")

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())

    sessions: Mapped[list["MonitorSession"]] = relationship(back_populates="user", passive_deletes=True)
    faces: Mapped[list["Face"]] = relationship(back_populates="user", passive_deletes=True)

    @property
    def is_calibrated(self) -> bool:
        return self.base_ver == BASE_VER and self.base_ear is not None

    def baseline(self) -> dict | None:
        """-> dict cho core.features.normalize, hoac None neu chua hieu chinh."""
        if not self.is_calibrated:
            return None
        return {"ear": self.base_ear, "pitch": self.base_pitch, "blink": self.base_blink or 0.0}
