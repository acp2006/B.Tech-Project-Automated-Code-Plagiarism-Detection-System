from fastapi import APIRouter
from app.api.v1.endpoints import auth, submissions, analysis, reports, health, analytics, features, hise_endpoints, dashboard_endpoints, assignments, admin_diagnostics, communications

api_router = APIRouter()
api_router.include_router(health.router, tags=["health"])
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(submissions.router, prefix="/submissions", tags=["submissions"])
api_router.include_router(analysis.router, prefix="/analysis", tags=["analysis"])
api_router.include_router(reports.router, prefix="/reports", tags=["reports"])
api_router.include_router(analytics.router, prefix="/analytics", tags=["analytics"])
api_router.include_router(features.router, prefix="/features", tags=["features"])
api_router.include_router(hise_endpoints.router, prefix="/hise", tags=["hise"])
api_router.include_router(hise_endpoints.router, prefix="/similarity", tags=["similarity"])
api_router.include_router(hise_endpoints.router, prefix="/evidence", tags=["evidence"])
api_router.include_router(hise_endpoints.router, prefix="/risk", tags=["risk"])

from app.api.batch_processing import router as batch_router

api_router.include_router(dashboard_endpoints.router, prefix="/dashboard", tags=["dashboard"])
api_router.include_router(assignments.router, prefix="/assignments", tags=["assignments"])
api_router.include_router(admin_diagnostics.router, prefix="/admin", tags=["admin"])
api_router.include_router(communications.router, prefix="/comms", tags=["comms"])
api_router.include_router(batch_router, tags=["batch"])






