from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes.auth import router as auth_router
from app.api.routes.cve import router as cve_router
from app.api.routes.health import router as health_router
from app.api.routes.scan import router as scan_router
from app.core.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    description="CodeSentinel API for repository security analysis and CVE insights.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_ORIGIN, "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router, prefix=settings.API_V1_PREFIX)
app.include_router(auth_router, prefix=settings.API_V1_PREFIX)
app.include_router(scan_router, prefix=settings.API_V1_PREFIX)
app.include_router(cve_router, prefix=settings.API_V1_PREFIX)
