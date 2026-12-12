from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, String, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..database import Base

if TYPE_CHECKING:
    from .event import Event
    from .sample import Sample
    from .user import User


class MonitorSession(Base):
    """Phien lam viec: 'monitor' (giam sat), 'collect' (thu du lieu), 'yawdd:...' (dataset)..."""
    __tablename__ = "sessions"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    kind: Mapped[str] = mapped_column(String(100), nullable=False)
    started_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False,
                                                 server_default=func.now(), index=True)
    ended_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    # Bo sung so voi SQLite cu: thong ke tong hop khi dong phien, dung cho KPI "ti le tap trung"
    # {"frames": int, "avg_fps": float, "state_seconds": {"tinh_tao": s, "buon_ngu": s, ...}}
    stats: Mapped[dict | None] = mapped_column(JSONB)

    user: Mapped["User"] = relationship(back_populates="sessions")
    events: Mapped[list["Event"]] = relationship(back_populates="session", passive_deletes=True)
    samples: Mapped[list["Sample"]] = relationship(back_populates="session", passive_deletes=True)
