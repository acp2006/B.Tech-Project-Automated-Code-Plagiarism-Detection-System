from fastapi import APIRouter
from app.modules.admin.system_health import SystemHealthDiagnosticsEngine

router = APIRouter()
health_engine = SystemHealthDiagnosticsEngine()

@router.get("/health-diagnostics")
def get_system_health_diagnostics():
    """Retrieves live system health diagnostics including CPU usage, RAM consumption, DB size, and engine status."""
    return health_engine.get_system_health_report()
