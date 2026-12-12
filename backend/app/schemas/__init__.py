"""Pydantic schemas: request / response REST va payload WebSocket."""
from __future__ import annotations

import re
from datetime import datetime
from typing import Generic, Literal, TypeVar

from pydantic import BaseModel, ConfigDict, Field, field_validator

EventType = Literal["drowsy", "yawn", "distracted", "no_face"]
T = TypeVar("T")
_EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


class Page(BaseModel, Generic[T]):
    items: list[T]
    total: int
    limit: int
    offset: int


# ─── Auth ────────────────────────────────────────────────────────────────────
def _check_email(v: str) -> str:
    v = v.strip().lower()
    if not _EMAIL_RE.match(v) or len(v) > 255:
        raise ValueError("Email khong hop le")
    return v


def _check_password(v: str) -> str:
    if len(v) < 6:
        raise ValueError("Mat khau toi thieu 6 ky tu")
    if len(v.encode("utf-8")) > 72:
        raise ValueError("Mat khau toi da 72 byte")
    return v


class RegisterIn(BaseModel):
    name: str = Field(..., min_length=2, max_length=100, description="Ten tai xe (duy nhat)")
    email: str
    password: str

    @field_validator("name")
    @classmethod
    def _name(cls, v: str) -> str:
        v = " ".join(v.split())
        if len(v) < 2:
            raise ValueError("Ten tai xe toi thieu 2 ky tu")
        return v

    @field_validator("email")
    @classmethod
    def _email(cls, v: str) -> str:
        return _check_email(v)

    @field_validator("password")
    @classmethod
    def _password(cls, v: str) -> str:
        return _check_password(v)


class LoginIn(BaseModel):
    email: str
    password: str

    @field_validator("email")
    @classmethod
    def _email(cls, v: str) -> str:
        return v.strip().lower()


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: str
    role: Literal["driver", "admin"]
    created_at: datetime
    base_ear: float | None = None
    base_pitch: float | None = None
    base_blink: float | None = None
    base_ver: int = 0
    is_calibrated: bool = False
    has_face_enrolled: bool = False
    faces_count: int = 0


class TokenOut(BaseModel):
    access_token: str
    token_type: Literal["bearer"] = "bearer"
    expires_in: int
    user: UserOut


# ─── Dang ky khuon mat / hieu chinh ──────────────────────────────────────────
class EnrollIn(BaseModel):
    images: list[str] = Field(default_factory=list, max_length=80,
                              description="Anh JPEG/PNG dang base64 hoac data URL")
    embeddings: list[list[float]] = Field(default_factory=list, max_length=80,
                                          description="Hoac gui san vector SFace 128 chieu")
    replace: bool = Field(True, description="True: ghi de khuon mat cu; False: them vao")


class EnrollOut(BaseModel):
    user: UserOut
    saved: int
    images_received: int
    images_without_face: int
    similar_to: str | None = None
    similarity: float | None = None
    warning: str | None = None


class CalibrateIn(BaseModel):
    images: list[str] = Field(..., min_length=1, max_length=120)


class CalibrateOut(BaseModel):
    user: UserOut
    frames_used: int
    images_received: int
    baseline: dict


# ─── Phien & su kien ─────────────────────────────────────────────────────────
class SessionStartIn(BaseModel):
    kind: str = Field("monitor", min_length=1, max_length=100)


class SessionOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    user_name: str | None = None
    kind: str
    started_at: datetime
    ended_at: datetime | None
    stats: dict | None = None
    duration_seconds: float | None = None
    event_count: int = 0
    event_counts: dict[str, int] = {}


class EventOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    session_id: int
    user_id: int | None = None
    user_name: str | None = None
    timestamp: datetime
    type: EventType
    level: int
    score: float | None


# ─── WebSocket ───────────────────────────────────────────────────────────────
class WSClientMessage(BaseModel):
    """Tin nhan text tu client. Frame anh gui dang binary (JPEG)."""
    type: Literal["calibrate", "stop", "ping"]


class WSHello(BaseModel):
    type: Literal["hello"] = "hello"
    session_id: int
    user: UserOut
    phase: Literal["calibrating", "monitoring"]
    calibration_seconds: float
    faceid_enabled: bool
    ai: dict


class WSError(BaseModel):
    type: Literal["error"] = "error"
    code: str
    message: str
    fatal: bool = False
