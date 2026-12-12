"""Bien moi truong (backend/.env) va nguong cua bo quyet dinh Detector."""
from __future__ import annotations

import argparse
import logging
import os
import secrets
from dataclasses import dataclass, field
from pathlib import Path

from dotenv import load_dotenv

BACKEND_DIR = Path(__file__).resolve().parent.parent
PROJECT_ROOT = BACKEND_DIR.parent
load_dotenv(BACKEND_DIR / ".env")

log = logging.getLogger(__name__)


def _path(name: str, default: str) -> Path:
    p = Path(os.getenv(name) or default)
    return p if p.is_absolute() else PROJECT_ROOT / p


def _float(name: str, default: float) -> float:
    raw = os.getenv(name)
    if raw in (None, ""):
        return default
    try:
        return float(raw)
    except ValueError as exc:
        raise ValueError(f"Bien moi truong {name}={raw!r} phai la so") from exc


def _int(name: str, default: int) -> int:
    return int(_float(name, default))


def _jwt_secret() -> str:
    key = os.getenv("JWT_SECRET_KEY", "")
    if not key:
        log.warning("Chua dat JWT_SECRET_KEY -> dung khoa ngau nhien tam thoi "
                    "(moi token mat hieu luc khi khoi dong lai server)")
        return secrets.token_urlsafe(48)
    return key


@dataclass(frozen=True)
class Settings:
    database_url: str = field(default_factory=lambda: os.getenv(
        "DATABASE_URL", "postgresql+psycopg://driver:driver@localhost:5432/driver_monitor"))
    db_connect_retries: int = field(default_factory=lambda: _int("DB_CONNECT_RETRIES", 10))
    db_retry_delay: float = field(default_factory=lambda: _float("DB_RETRY_DELAY", 2.0))

    jwt_secret_key: str = field(default_factory=_jwt_secret)
    jwt_algorithm: str = field(default_factory=lambda: os.getenv("JWT_ALGORITHM", "HS256"))
    jwt_expire_minutes: int = field(default_factory=lambda: _int("JWT_EXPIRE_MINUTES", 720))

    cors_origins: tuple[str, ...] = field(default_factory=lambda: tuple(
        o.strip() for o in os.getenv("CORS_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173").split(",")
        if o.strip()))

    model_window_path: Path = field(default_factory=lambda: _path("MODEL_WINDOW_PATH", "model_window.joblib"))
    model_frame_path: Path = field(default_factory=lambda: _path("MODEL_FRAME_PATH", "model_frame.joblib"))
    sface_model_path: Path = field(default_factory=lambda: _path(
        "SFACE_MODEL_PATH", "models/face_recognition_sface_2021dec.onnx"))
    expression_models_dir: Path = field(default_factory=lambda: _path("EXPRESSION_MODELS_DIR", "backend/models"))

    calibration_seconds: float = field(default_factory=lambda: _float("CALIBRATION_SECONDS", 8.0))
    faceid_interval: float = field(default_factory=lambda: _float("FACEID_INTERVAL", 1.0))
    max_frame_bytes: int = field(default_factory=lambda: _int("MAX_FRAME_BYTES", 2_000_000))
    max_frame_side: int = field(default_factory=lambda: _int("MAX_FRAME_SIDE", 960))
    stall_seconds: float = field(default_factory=lambda: _float("STALL_SECONDS", 5.0))
    max_live_streams: int = field(default_factory=lambda: _int("MAX_LIVE_STREAMS", 4))
    app_timezone: str = field(default_factory=lambda: os.getenv("APP_TIMEZONE", "Asia/Ho_Chi_Minh"))


settings = Settings()


def detector_defaults() -> dict:
    """Nguong mac dinh cua Detector, doc tu core.detector.add_detector_args (nguon duy nhat,
    giong het ban desktop: hysteresis yaw 0.25/0.20, open_veto 0.25, smooth 10 / 0.6,
    release_after 0.4s, hold_alert 1.5s...)."""
    from .core import detector as D
    ns = D.add_detector_args(argparse.ArgumentParser()).parse_args([])
    d = vars(ns)
    d.pop("model_window", None)
    d.pop("model_frame", None)
    return d
