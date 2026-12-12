"""Dang ky / dang nhap / thong tin tai khoan hien tai (JWT)."""
from __future__ import annotations

import logging

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from ..config import settings
from ..core.security import create_access_token, get_current_user, hash_password, verify_password
from ..database import get_db
from ..models import User
from ..schemas import LoginIn, RegisterIn, TokenOut, UserOut
from .common import user_out

router = APIRouter(prefix="/api/auth", tags=["auth"])
log = logging.getLogger(__name__)


def _token_response(db: Session, user: User) -> TokenOut:
    return TokenOut(access_token=create_access_token(user), expires_in=settings.jwt_expire_minutes * 60,
                    user=user_out(db, user))


def _authenticate(db: Session, email: str, password: str) -> User:
    user = db.scalar(select(User).where(User.email == email.strip().lower()))
    # Cung 1 thong bao cho "sai email" va "sai mat khau" de khong lo email nao da dang ky
    if user is None or not verify_password(password, user.password_hash):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Email hoac mat khau khong dung",
                            headers={"WWW-Authenticate": "Bearer"})
    return user


@router.post("/register", response_model=TokenOut, status_code=status.HTTP_201_CREATED)
def register(body: RegisterIn, db: Session = Depends(get_db)):
    if db.scalar(select(User.id).where(User.email == body.email)):
        raise HTTPException(status.HTTP_409_CONFLICT, "Email da duoc dang ky")
    if db.scalar(select(User.id).where(func.lower(User.name) == body.name.lower())):
        raise HTTPException(status.HTTP_409_CONFLICT, "Ten tai xe da ton tai, hay chon ten khac")
    user = User(name=body.name, email=body.email, password_hash=hash_password(body.password), role="driver")
    db.add(user)
    try:
        db.commit()
    except IntegrityError as exc:   # 2 request dang ky dong thoi cung email/ten
        db.rollback()
        raise HTTPException(status.HTTP_409_CONFLICT, "Email hoac ten tai xe da ton tai") from exc
    db.refresh(user)
    log.info("Dang ky tai khoan moi: %s <%s>", user.name, user.email)
    return _token_response(db, user)


@router.post("/login", response_model=TokenOut)
def login(body: LoginIn, db: Session = Depends(get_db)):
    return _token_response(db, _authenticate(db, body.email, body.password))


@router.post("/token", response_model=TokenOut, include_in_schema=True,
             summary="Dang nhap dang form OAuth2 (username = email) — dung cho nut Authorize tren /docs")
def login_form(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    return _token_response(db, _authenticate(db, form.username, form.password))


@router.get("/me", response_model=UserOut)
def me(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return user_out(db, user)
