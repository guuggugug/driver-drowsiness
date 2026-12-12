"""Ket noi PostgreSQL (SQLAlchemy 2, dong bo + connection pool, driver psycopg 3).

- Bang duoc tao/nang cap bang Alembic (scripts/init_db.py -> `alembic upgrade head`).
- Khoi dong server: thu ket noi DB_CONNECT_RETRIES lan; that bai thi server van chay, cac API
  can CSDL tra HTTP 503 kem ly do (khong nuot loi). DB len muon -> tu ket noi lai.
"""
from __future__ import annotations

import logging
import threading
import time
from collections.abc import Iterator

from fastapi import HTTPException, status
from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from .config import settings

log = logging.getLogger(__name__)
RECONNECT_INTERVAL = 5.0

engine = create_engine(settings.database_url, pool_pre_ping=True, pool_size=10, max_overflow=10,
                       connect_args={"connect_timeout": 5})
SessionLocal = sessionmaker(engine, expire_on_commit=False)


class Base(DeclarativeBase):
    pass


def short_error(exc: BaseException) -> str:
    msg = str(exc).strip()
    return f"{type(exc).__name__}: {msg.splitlines()[0] if msg else ''}"


class DBState:
    def __init__(self):
        self.ready = False
        self.error: str | None = "Chua ket noi"
        self.last_try = 0.0
        self.lock = threading.Lock()

    def as_dict(self) -> dict:
        return {"ready": self.ready, "error": self.error}


db_state = DBState()


def wait_for_db(retries: int = 1, delay: float = 0.0) -> bool:
    """Thu `SELECT 1` toi da `retries` lan. Cap nhat db_state."""
    with db_state.lock:
        for attempt in range(1, retries + 1):
            db_state.last_try = time.monotonic()
            try:
                with engine.connect() as con:
                    con.execute(text("SELECT 1"))
                    has_schema = con.execute(text("SELECT to_regclass('public.users')")).scalar() is not None
                if not has_schema:
                    db_state.ready = False
                    db_state.error = "CSDL chua co bang -> chay: python scripts/init_db.py"
                    log.error(db_state.error)
                    return False
                db_state.ready, db_state.error = True, None
                return True
            except SQLAlchemyError as exc:
                db_state.ready, db_state.error = False, short_error(exc)
                log.warning("Ket noi PostgreSQL that bai (lan %d/%d): %s", attempt, retries, db_state.error)
                if attempt < retries:
                    time.sleep(delay)
        return False


def close_orphan_sessions() -> int:
    """Phien 'monitor' chua dong tu lan chay truoc (server tat dot ngot) -> dong lai."""
    with engine.begin() as con:
        return con.execute(text("UPDATE sessions SET ended_at = now() "
                                "WHERE ended_at IS NULL AND kind = 'monitor'")).rowcount


def mark_unavailable(exc: BaseException) -> None:
    db_state.ready, db_state.error = False, short_error(exc)


def ensure_ready() -> None:
    """Nem HTTP 503 neu CSDL chua san sang (thu ket noi lai neu da du lau)."""
    if db_state.ready:
        return
    if time.monotonic() - db_state.last_try >= RECONNECT_INTERVAL:
        wait_for_db()
    if not db_state.ready:
        raise HTTPException(status.HTTP_503_SERVICE_UNAVAILABLE, f"PostgreSQL chua san sang: {db_state.error}")


def get_db() -> Iterator[Session]:
    """Dependency FastAPI: 1 phien lam viec CSDL cho moi request."""
    ensure_ready()
    with SessionLocal() as db:
        yield db
