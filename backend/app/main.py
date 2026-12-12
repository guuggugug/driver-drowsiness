"""Entrypoint FastAPI.

Chay (tu thu muc backend/):
    uvicorn app.main:app --host 127.0.0.1 --port 8000
Tai lieu API: http://127.0.0.1:8000/docs
"""
from __future__ import annotations

import asyncio
import logging
from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.exc import DBAPIError, OperationalError, SQLAlchemyError

from .api import auth, events, sessions, stats, users
from .config import detector_defaults, settings
from .core.ml_adapter import MLRegistry
from .core.pipeline import ImageAnalyzer
from .core.security import get_current_user
from .database import close_orphan_sessions, db_state, mark_unavailable, wait_for_db
from .models import User
from .ws import monitor

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
log = logging.getLogger("driver_monitor")


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Nap model va ket noi CSDL (co retry + sleep) ngoai event loop
    app.state.ml = await asyncio.to_thread(MLRegistry, settings.model_window_path,
                                           settings.model_frame_path, settings.expression_models_dir)
    app.state.analyzer = ImageAnalyzer(str(settings.sface_model_path))
    app.state.live_sessions = {}
    log.info("AI: %s", app.state.ml.info())
    if await asyncio.to_thread(wait_for_db, settings.db_connect_retries, settings.db_retry_delay):
        n = await asyncio.to_thread(close_orphan_sessions)
        if n:
            log.warning("Da dong %d phien giam sat bi bo do tu lan chay truoc", n)
        log.info("Da ket noi PostgreSQL")
    else:
        log.error("PostgreSQL chua san sang: %s. Server van chay; API can CSDL tra 503 "
                  "va se tu ket noi lai khi CSDL san sang.", db_state.error)
    yield
    log.info("Tat server (%d luong camera dang mo)", len(app.state.live_sessions))


app = FastAPI(title="Driver Drowsiness Monitor API", version="2.0.0", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=list(settings.cors_origins), allow_credentials=True,
                   allow_methods=["*"], allow_headers=["*"])


@app.exception_handler(SQLAlchemyError)
async def _db_error(request: Request, exc: SQLAlchemyError):
    if isinstance(exc, OperationalError) or (isinstance(exc, DBAPIError) and exc.connection_invalidated):
        mark_unavailable(exc)
        log.error("Mat ket noi PostgreSQL (%s): %s", request.url.path, exc)
        return JSONResponse(status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                            content={"detail": f"PostgreSQL khong san sang: {db_state.error}"})
    log.exception("Loi CSDL khi xu ly %s", request.url.path)
    return JSONResponse(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                        content={"detail": f"Loi CSDL: {type(exc).__name__}"})


@app.get("/health", tags=["system"], summary="Kiem tra song (cong khai, khong chua du lieu)")
def health():
    return {"status": "ok" if db_state.ready else "degraded", "database": db_state.ready}


@app.get("/api/system", tags=["system"])
def system_info(request: Request, _: User = Depends(get_current_user)):
    """Che do AI dang chay, nguong Detector, trang thai CSDL."""
    return {"database": db_state.as_dict(), "ai": request.app.state.ml.info(),
            "detector_defaults": detector_defaults(),
            "calibration_seconds": settings.calibration_seconds,
            "live_streams": len(request.app.state.live_sessions)}


app.include_router(auth.router)
app.include_router(users.router)
app.include_router(sessions.router)
app.include_router(events.router)
app.include_router(stats.router)
app.include_router(monitor.router)
