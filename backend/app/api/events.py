"""Lich su su kien canh bao (loc theo phien, tai xe, loai, muc, khoang thoi gian)."""
from __future__ import annotations

from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from ..core.security import get_current_user, scope_user_id
from ..database import get_db
from ..models import Event, MonitorSession, User
from ..schemas import EventOut, EventType, Page

router = APIRouter(prefix="/api/events", tags=["events"])


@router.get("", response_model=Page[EventOut])
def list_events(session_id: int | None = None, user_id: int | None = None,
                type: EventType | None = Query(None, description="drowsy | yawn | distracted | no_face"),
                level: int | None = Query(None, ge=1, le=2),
                start: datetime | None = Query(None, alias="from", description="ISO 8601, vd 2026-12-01T00:00:00+07:00"),
                end: datetime | None = Query(None, alias="to"),
                limit: int = Query(50, ge=1, le=500), offset: int = Query(0, ge=0),
                current: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if start and end and end <= start:
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY, "'to' phai sau 'from'")
    uid = scope_user_id(current, user_id)
    conds = []
    if uid is not None:
        conds.append(MonitorSession.user_id == uid)
    if session_id is not None:
        conds.append(Event.session_id == session_id)
    if type:
        conds.append(Event.type == type)
    if level is not None:
        conds.append(Event.level == level)
    if start:
        conds.append(Event.timestamp >= start)
    if end:
        conds.append(Event.timestamp < end)
    base = select(Event).join(MonitorSession, MonitorSession.id == Event.session_id)
    total = db.scalar(select(func.count()).select_from(base.where(*conds).subquery()))
    rows = db.execute(select(Event, MonitorSession.user_id, User.name)
                      .join(MonitorSession, MonitorSession.id == Event.session_id)
                      .join(User, User.id == MonitorSession.user_id).where(*conds)
                      .order_by(Event.timestamp.desc()).limit(limit).offset(offset)).all()
    items = []
    for ev, uid_, name in rows:
        o = EventOut.model_validate(ev)
        o.user_id, o.user_name = uid_, name
        items.append(o)
    return Page[EventOut](items=items, total=total, limit=limit, offset=offset)
