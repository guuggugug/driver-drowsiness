"""Xac thuc: bam mat khau (bcrypt), JWT access token (PyJWT), dependency bao ve route."""
from __future__ import annotations

from datetime import datetime, timedelta, timezone

import bcrypt
import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from ..config import settings
from ..database import get_db
from ..models import User

# bcrypt chi dung 72 byte dau cua mat khau -> chan mat khau dai hon de khong bi cat ngam
BCRYPT_MAX_BYTES = 72

# tokenUrl: endpoint nhan form OAuth2 (dung cho nut "Authorize" tren /docs)
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/token", auto_error=False)


class TokenError(Exception):
    """Token sai chu ky / het han / thieu truong."""


def hash_password(password: str) -> str:
    raw = password.encode("utf-8")
    if len(raw) > BCRYPT_MAX_BYTES:
        raise ValueError(f"Mat khau toi da {BCRYPT_MAX_BYTES} byte")
    return bcrypt.hashpw(raw, bcrypt.gensalt()).decode("ascii")


def verify_password(password: str, password_hash: str) -> bool:
    raw = password.encode("utf-8")
    if len(raw) > BCRYPT_MAX_BYTES:
        return False
    try:
        return bcrypt.checkpw(raw, password_hash.encode("ascii"))
    except ValueError:   # hash hong / khong phai bcrypt
        return False


def create_access_token(user: User, expires_minutes: int | None = None) -> str:
    now = datetime.now(timezone.utc)
    exp = now + timedelta(minutes=expires_minutes or settings.jwt_expire_minutes)
    payload = {"sub": str(user.id), "name": user.name, "role": user.role,
               "iat": int(now.timestamp()), "exp": int(exp.timestamp())}
    return jwt.encode(payload, settings.jwt_secret_key, algorithm=settings.jwt_algorithm)


def decode_access_token(token: str) -> dict:
    """-> payload. Nem TokenError neu token khong hop le hoac het han."""
    try:
        payload = jwt.decode(token, settings.jwt_secret_key, algorithms=[settings.jwt_algorithm],
                             options={"require": ["sub", "exp"]})
    except jwt.ExpiredSignatureError as exc:
        raise TokenError("Phien dang nhap da het han") from exc
    except jwt.PyJWTError as exc:
        raise TokenError(f"Token khong hop le: {exc}") from exc
    try:
        payload["user_id"] = int(payload["sub"])
    except (TypeError, ValueError) as exc:
        raise TokenError("Token khong hop le: 'sub' khong phai ma nguoi dung") from exc
    return payload


def user_from_token(db: Session, token: str) -> User:
    """Dung chung cho REST va WebSocket. Nem TokenError neu khong xac thuc duoc."""
    payload = decode_access_token(token)
    user = db.get(User, payload["user_id"])
    if user is None:
        raise TokenError("Tai khoan khong con ton tai")
    return user


def _unauthorized(msg: str) -> HTTPException:
    return HTTPException(status.HTTP_401_UNAUTHORIZED, msg, headers={"WWW-Authenticate": "Bearer"})


def get_current_user(token: str | None = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> User:
    """Dependency: bat buoc header `Authorization: Bearer <token>`."""
    if not token:
        raise _unauthorized("Chua dang nhap (thieu Bearer token)")
    try:
        return user_from_token(db, token)
    except TokenError as exc:
        raise _unauthorized(str(exc)) from exc


def require_admin(user: User = Depends(get_current_user)) -> User:
    if user.role != "admin":
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Chi tai khoan admin moi duoc thuc hien")
    return user


def scope_user_id(current: User, requested_user_id: int | None) -> int | None:
    """Phan quyen du lieu: driver chi xem cua minh; admin xem tat ca hoac loc theo user_id.
    -> user_id dung de loc (None = tat ca, chi admin)."""
    if current.role == "admin":
        return requested_user_id
    if requested_user_id is not None and requested_user_id != current.id:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Tai xe chi duoc xem du lieu cua chinh minh")
    return current.id
