"""Khoi tao / nang cap CSDL PostgreSQL bang Alembic.

Chay tu thu muc backend/:
    python scripts/init_db.py                       # cho DB san sang -> alembic upgrade head
    python scripts/init_db.py --create-admin --name admin --email admin@example.com --password matkhau
    python scripts/init_db.py --reset               # XOA toan bo bang roi tao lai (chi dung khi dev)
"""
from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BACKEND_DIR))

from alembic import command  # noqa: E402
from alembic.config import Config  # noqa: E402
from sqlalchemy import inspect, select, text  # noqa: E402

from app.config import settings  # noqa: E402
from app.database import SessionLocal, engine, short_error  # noqa: E402

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
log = logging.getLogger("init_db")


def wait_for_postgres(retries: int, delay: float) -> None:
    import time
    from sqlalchemy.exc import SQLAlchemyError
    for i in range(1, retries + 1):
        try:
            with engine.connect() as con:
                con.execute(text("SELECT 1"))
            return
        except SQLAlchemyError as exc:
            log.warning("PostgreSQL chua san sang (lan %d/%d): %s", i, retries, short_error(exc))
            if i == retries:
                raise SystemExit("Khong ket noi duoc PostgreSQL. Da chay `docker compose up -d` chua? "
                                 f"DATABASE_URL={settings.database_url}") from exc
            time.sleep(delay)


def alembic_cfg() -> Config:
    cfg = Config(str(BACKEND_DIR / "alembic.ini"))
    cfg.set_main_option("script_location", str(BACKEND_DIR / "migrations"))
    return cfg


def create_admin(name: str, email: str, password: str) -> None:
    from app.core.security import hash_password
    from app.models import User
    if len(password) < 6:
        raise SystemExit("Mat khau toi thieu 6 ky tu")
    with SessionLocal() as db:
        u = db.scalar(select(User).where((User.email == email.lower()) | (User.name == name)))
        if u is None:
            u = User(name=name, email=email.lower(), password_hash=hash_password(password), role="admin")
            db.add(u)
            print(f"Da tao tai khoan admin '{name}' <{email}>")
        else:
            u.role = "admin"
            u.password_hash = hash_password(password)
            print(f"Tai khoan '{u.name}' da ton tai -> nang quyen admin va dat lai mat khau")
        db.commit()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--reset", action="store_true", help="xoa toan bo bang roi tao lai (MAT DU LIEU)")
    ap.add_argument("--create-admin", action="store_true")
    ap.add_argument("--name")
    ap.add_argument("--email")
    ap.add_argument("--password")
    args = ap.parse_args()

    wait_for_postgres(settings.db_connect_retries, settings.db_retry_delay)
    cfg = alembic_cfg()
    if args.reset:
        log.warning("--reset: ha toan bo migration (xoa bang)")
        command.downgrade(cfg, "base")
    command.upgrade(cfg, "head")
    tables = sorted(inspect(engine).get_table_names())
    print("CSDL san sang. Bang:", ", ".join(tables))

    if args.create_admin:
        if not (args.name and args.email and args.password):
            raise SystemExit("--create-admin can --name, --email va --password")
        create_admin(args.name, args.email, args.password)


if __name__ == "__main__":
    main()
