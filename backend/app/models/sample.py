from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, Float, ForeignKey, Integer, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..database import Base

if TYPE_CHECKING:
    from .session import MonitorSession


class Sample(Base):
    """Mau dac trung da chuan hoa (dung de train). label: 0 tinh tao, 1 buon ngu, 2 ngap."""
    __tablename__ = "samples"

    id: Mapped[int] = mapped_column(primary_key=True)
    session_id: Mapped[int] = mapped_column(ForeignKey("sessions.id", ondelete="CASCADE"), nullable=False, index=True)
    timestamp: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    ear_n: Mapped[float | None] = mapped_column(Float)
    mar: Mapped[float | None] = mapped_column(Float)
    dpitch: Mapped[float | None] = mapped_column(Float)
    roll: Mapped[float | None] = mapped_column(Float)
    yaw: Mapped[float | None] = mapped_column(Float, default=0.0, server_default="0")
    blink: Mapped[float | None] = mapped_column(Float)   # NULL = du lieu cu (truoc khi co blendshape)
    jaw: Mapped[float | None] = mapped_column(Float)
    label: Mapped[int] = mapped_column(Integer, nullable=False)

    session: Mapped["MonitorSession"] = relationship(back_populates="samples")
