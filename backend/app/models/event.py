from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, Float, ForeignKey, Index, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..database import Base

if TYPE_CHECKING:
    from .session import MonitorSession

EVENT_TYPES = ("drowsy", "yawn", "distracted", "no_face")


class Event(Base):
    """Su kien canh bao. type: drowsy | yawn | distracted | no_face; level: 1 canh bao, 2 nguy hiem."""
    __tablename__ = "events"
    __table_args__ = (
        Index("ix_events_session_id", "session_id"),
        Index("ix_events_timestamp", "timestamp"),
        Index("ix_events_session_timestamp", "session_id", "timestamp"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    session_id: Mapped[int] = mapped_column(ForeignKey("sessions.id", ondelete="CASCADE"), nullable=False)
    timestamp: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    type: Mapped[str] = mapped_column(String(20), nullable=False)
    level: Mapped[int] = mapped_column(Integer, nullable=False)
    score: Mapped[float | None] = mapped_column(Float)

    session: Mapped["MonitorSession"] = relationship(back_populates="events")
