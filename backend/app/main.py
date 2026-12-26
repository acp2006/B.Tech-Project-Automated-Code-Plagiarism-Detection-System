from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select

from app.core.config import settings
from app.infrastructure.db.connection import engine, Base, SessionLocal
from app.api.v1.api_router import api_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Initialize DB tables automatically on startup for local development simplicity
    async with engine.begin() as conn:
        from app.infrastructure.db import models
        await conn.run_sync(Base.metadata.create_all)

    # Asynchronously seed default roles and default active faculty/admin accounts if not present
    from app.infrastructure.db.models import RoleDB, UserDB
    from app.core.security import get_password_hash
    from datetime import datetime, timezone

    async with SessionLocal() as db:
        res = await db.execute(select(RoleDB))
        if not res.scalars().first():
            roles = [
                RoleDB(name="ADMIN", description="System Administrator controls"),
                RoleDB(name="FACULTY", description="Faculty instructors evaluation access"),
                RoleDB(name="HOD", description="Department Head access"),
                RoleDB(name="OFFICIAL", description="University Official access")
            ]
            db.add_all(roles)
            await db.commit()

        # Seed Faculty Account
        fac_res = await db.execute(select(UserDB).where(UserDB.email == "faculty@vit.ac.in"))
        fac = fac_res.scalars().first()
        if not fac:
            fac = UserDB(
                email="faculty@vit.ac.in",
                official_email="faculty@vit.ac.in",
                hashed_password=get_password_hash("faculty123"),
                first_name="Faculty",
                last_name="User",
                full_name="Dr. Faculty User",
                department="Computer Science & Engineering",
                designation="Associate Professor",
                role="FACULTY",
                status="ACTIVE",
                email_verified=True,
                first_login=False,
                created_at=datetime.now(timezone.utc)
            )
            db.add(fac)
        else:
            fac.status = "ACTIVE"
            fac.email_verified = True
            fac.first_login = False
            fac.hashed_password = get_password_hash("faculty123")

        # Seed Admin Account
        admin_res = await db.execute(select(UserDB).where(UserDB.email == "admin@vit.ac.in"))
        admin_user = admin_res.scalars().first()
        if not admin_user:
            admin_user = UserDB(
                email="admin@vit.ac.in",
                official_email="admin@vit.ac.in",
                hashed_password=get_password_hash("admin123"),
                first_name="System",
                last_name="Admin",
                full_name="System Administrator",
                department="Academic Affairs",
                designation="Platform Administrator",
                role="ADMIN",
                status="ACTIVE",
                email_verified=True,
                first_login=False,
                created_at=datetime.now(timezone.utc)
            )
            db.add(admin_user)
        else:
            admin_user.status = "ACTIVE"
            admin_user.email_verified = True
            admin_user.first_login = False
            admin_user.hashed_password = get_password_hash("admin123")

        await db.commit()
    yield


app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    lifespan=lifespan
)

# High-resilience CORS configuration for frontend dev, preview, and local hosts
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:8005",
        "http://127.0.0.1:8005",
    ],
    allow_origin_regex=r"^https?://(localhost|127\.0\.0\.1)(:[0-9]+)?$",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global unhandled exception handler ensuring clean JSON with CORS headers
from fastapi import Request
from fastapi.responses import JSONResponse
import logging

logger = logging.getLogger("uvicorn.error")

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled system exception at {request.url.path}: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal System Error",
            "detail": str(exc),
            "path": request.url.path,
        }
    )

# Include API endpoints
app.include_router(api_router, prefix=settings.API_V1_STR)

@app.get("/health", tags=["health"])
async def root_health_check():
    """Root-level health check endpoint for container orchestrators and frontend connectivity checks."""
    return {
        "status": "healthy",
        "service": "Veritas Code Plagiarism & Integrity Engine",
        "version": "3.2.0",
        "port": 8005
    }

@app.get("/")
async def root():
    return {
        "title": "AUTOMATED CODE PLAGIARISM & STRUCTURAL DEFECT DETECTOR",
        "engine": "Veritas Real-Time Institutional Code Intelligence Engine",
        "developer": "AVANEESH CHANDRA PAWAR (23BCT0070)",
        "team": [
            "Nilay Nischal (23BCI0183)",
            "Avaneesh Chandra Pawar (23BCT0070)",
            "Ekant Aman (23BCT0180)"
        ],
        "subject": "Design and Analysis of Algorithms (DAA)",
        "target_audience": "Faculty, HOD & Management Evaluation Portal",
        "status": "ONLINE",
        "version": "3.2.0",
        "docs": "/docs",
        "health": "/health",
        "api_v1": "/api/v1"
    }


