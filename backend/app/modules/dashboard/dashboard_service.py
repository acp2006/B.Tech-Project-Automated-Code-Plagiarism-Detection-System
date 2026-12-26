from typing import Any, Dict, List
from app.modules.dashboard.high_risk_queue import HighRiskQueueManager
from app.modules.dashboard.student_leaderboard import StudentLeaderboardEngine
from app.modules.analytics.analytics_service import SmartAnalyticsEngineService

class ExecutiveDashboardService:
    """Orchestrator for executive dashboard metrics, high-risk queue management, and student performance analytics."""

    def __init__(self):
        self.queue_manager = HighRiskQueueManager()
        self.leaderboard_engine = StudentLeaderboardEngine()
        self.analytics_service = SmartAnalyticsEngineService()

    def get_dashboard_overview(
        self,
        submissions: List[Dict[str, Any]],
        similarities: List[Dict[str, Any]],
        defects: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        analytics = self.analytics_service.compute_dashboard_analytics(submissions, similarities, defects)
        high_risk_queue = self.queue_manager.filter_high_risk_cases(similarities)
        leaderboard = self.leaderboard_engine.compute_student_leaderboard(submissions)

        return {
            "analytics_overview": analytics["metrics"],
            "high_risk_queue_summary": {
                "high_risk_count": len(high_risk_queue),
                "top_high_risk_cases": high_risk_queue[:5]
            },
            "student_leaderboard": leaderboard,
            "system_health": "HEALTHY",
            "smart_insights": analytics["smart_insights"]
        }
