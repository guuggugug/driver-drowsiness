"""Thong ke cho Dashboard (Recharts): KPI tong hop va dien bien theo thoi gian."""
from __future__ import annotations

from collections import Counter, defaultdict
from datetime import datetime, timedelta
from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from ..config import settings
from ..core.security import get_current_user, scope_user_id
from ..database import get_db
from ..models import EVENT_TYPES, Event, MonitorSession, User

router = APIRouter(prefix="/api/stats", tags=["stats"])
TZ = settings.app_timezone
STEP = {"minute": timedelta(minutes=1), "hour": timedelta(hours=1), "day": timedelta(days=1)}
LABEL_FMT = {"minute": "%H:%M", "hour": "%d/%m %Hh", "day": "%d/%m"}
MAX_POINTS = 1500


def _since(db: Session, days: int) -> datetime:
    return db.scalar(select(func.now())) - timedelta(days=days)


def _local(db: Session, ts) -> datetime:
    """timestamptz -> gio dia phuong (naive) theo APP_TIMEZONE, tinh boi PostgreSQL."""
    return db.scalar(select(func.timezone(TZ, ts)))


def _truncate(t: datetime, bucket: str) -> datetime:
    t = t.replace(second=0, microsecond=0)
    if bucket in ("hour", "day"):
        t = t.replace(minute=0)
    if bucket == "day":
        t = t.replace(hour=0)
    return t


@router.get("/summary")
def summary(days: int = Query(7, ge=1, le=365), user_id: int | None = None,
            current: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """KPI: tong phien, tong canh bao, so lan buon ngu muc nguy hiem, ti le tap trung..."""
    uid = scope_user_id(current, user_id)
    since = _since(db, days)
    sq = select(MonitorSession).where(MonitorSession.kind == "monitor", MonitorSession.started_at >= since)
    if uid is not None:
        sq = sq.where(MonitorSession.user_id == uid)
    sessions = db.scalars(sq).all()
    state: Counter = Counter()
    for s in sessions:
        state.update({k: float(v) for k, v in ((s.stats or {}).get("state_seconds") or {}).items()})
    monitored = sum(state.values())

    eq = (select(Event.type, Event.level, func.count()).join(MonitorSession)
          .where(Event.timestamp >= since).group_by(Event.type, Event.level))
    if uid is not None:
        eq = eq.where(MonitorSession.user_id == uid)
    by_type: Counter = Counter()
    by_level: Counter = Counter()
    danger = 0
    for t, lv, n in db.execute(eq):
        by_type[t] += n
        by_level[lv] += n
        if t == "drowsy" and lv == 2:
            danger += n
    total = sum(by_type.values())
    return {
        "days": days, "user_id": uid,
        "total_sessions": len(sessions),
        "active_sessions": sum(s.ended_at is None for s in sessions),
        "monitored_seconds": round(monitored, 1),
        "total_events": total,
        "drowsy_danger_events": danger,
        "events_by_type": [{"type": t, "count": by_type.get(t, 0)} for t in EVENT_TYPES],
        "events_by_level": {str(k): v for k, v in sorted(by_level.items())},
        "events_per_hour": round(total / (monitored / 3600), 2) if monitored >= 60 else None,
        # Ti le tap trung = thoi gian 'tinh_tao' / tong thoi gian giam sat
        "focus_rate": round(state.get("tinh_tao", 0) / monitored, 4) if monitored else None,
        "drowsy_rate": round(state.get("buon_ngu", 0) / monitored, 4) if monitored else None,
        "distracted_rate": round(state.get("nhin_cho_khac", 0) / monitored, 4) if monitored else None,
        "state_seconds": {k: round(v, 1) for k, v in state.items()},
    }


@router.get("/timeline")
def timeline(days: int = Query(7, ge=1, le=365),
             bucket: Literal["minute", "hour", "day"] | None = Query(None, description="Mac dinh: day (minute neu co session_id)"),
             user_id: int | None = None, session_id: int | None = None,
             current: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """Dien bien theo thoi gian: so canh bao tung loai + ti le thoi gian buon ngu / sao nhang."""
    uid = scope_user_id(current, user_id)
    ev_conds, s_conds = [], [MonitorSession.kind == "monitor"]
    if session_id is not None:
        s = db.get(MonitorSession, session_id)
        if s is None or (uid is not None and s.user_id != uid):
            raise HTTPException(status.HTTP_404_NOT_FOUND, f"Khong tim thay phien {session_id}")
        bucket = bucket or "minute"
        start_l = _truncate(_local(db, s.started_at), bucket)
        end_l = _truncate(_local(db, s.ended_at or func.now()), bucket)
        ev_conds.append(Event.session_id == session_id)
        s_conds.append(MonitorSession.id == session_id)
    else:
        bucket = bucket or "day"
        end_l = _truncate(_local(db, func.now()), bucket)
        since = _since(db, days)
        start_l = _truncate(_local(db, since), bucket)
        ev_conds.append(Event.timestamp >= since)
        s_conds.append(MonitorSession.started_at >= since)
    if uid is not None:
        ev_conds.append(MonitorSession.user_id == uid)
        s_conds.append(MonitorSession.user_id == uid)

    step = STEP[bucket]
    n_points = int((end_l - start_l) / step) + 1
    if n_points > MAX_POINTS:
        raise HTTPException(status.HTTP_422_UNPROCESSABLE_ENTITY,
                            f"Qua nhieu diem ({n_points}); hay chon bucket lon hon hoac it ngay hon")

    b_ev = func.date_trunc(bucket, func.timezone(TZ, Event.timestamp)).label("b")
    counts: dict[datetime, Counter] = defaultdict(Counter)
    for b, t, lv, n in db.execute(select(b_ev, Event.type, Event.level, func.count()).join(MonitorSession)
                                  .where(*ev_conds).group_by(b_ev, Event.type, Event.level)):
        counts[b][t] += n
        if t == "drowsy" and lv == 2:
            counts[b]["drowsy_danger"] += n

    # Ti le thoi gian theo trang thai: gan thong ke cua moi phien vao moc bat dau phien
    b_s = func.date_trunc(bucket, func.timezone(TZ, MonitorSession.started_at)).label("b")
    states: dict[datetime, Counter] = defaultdict(Counter)
    for b, stats in db.execute(select(b_s, MonitorSession.stats).where(*s_conds)):
        states[b].update({k: float(v) for k, v in ((stats or {}).get("state_seconds") or {}).items()})

    points = []
    for i in range(n_points):
        b = start_l + i * step
        c, st = counts.get(b, Counter()), states.get(b, Counter())
        mon = sum(st.values())
        points.append({
            "bucket": b.isoformat(), "label": b.strftime(LABEL_FMT[bucket]),
            **{t: c.get(t, 0) for t in EVENT_TYPES},
            "drowsy_danger": c.get("drowsy_danger", 0),
            "total": sum(c.get(t, 0) for t in EVENT_TYPES),
            "monitored_minutes": round(mon / 60, 2),
            "drowsy_pct": round(100 * st.get("buon_ngu", 0) / mon, 2) if mon else None,
            "distracted_pct": round(100 * st.get("nhin_cho_khac", 0) / mon, 2) if mon else None,
            "yawn_pct": round(100 * st.get("ngap", 0) / mon, 2) if mon else None,
        })
    return {"bucket": bucket, "timezone": TZ, "session_id": session_id, "points": points}
