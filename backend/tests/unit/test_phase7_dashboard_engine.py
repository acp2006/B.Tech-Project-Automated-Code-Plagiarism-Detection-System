import pytest
from app.modules.dashboard.high_risk_queue import HighRiskQueueManager
from app.modules.dashboard.student_leaderboard import StudentLeaderboardEngine
from app.modules.dashboard.dashboard_service import ExecutiveDashboardService

def test_high_risk_queue_manager():
    manager = HighRiskQueueManager()
    comparisons = [
        {"hise_id": "c1", "submission_a_id": "s1", "submission_b_id": "s2", "final_score": 0.92, "risk_level": "CRITICAL", "confidence": "VERY_HIGH"},
        {"hise_id": "c2", "submission_a_id": "s3", "submission_b_id": "s4", "final_score": 0.30, "risk_level": "LOW", "confidence": "LOW"}
    ]
    queue = manager.filter_high_risk_cases(comparisons)

    assert len(queue) == 1
    assert queue[0]["id"] == "c1"
    assert queue[0]["risk_level"] == "CRITICAL"

def test_student_leaderboard_engine():
    engine = StudentLeaderboardEngine()
    submissions = [
        {"user_id": "user_1", "id": "s1"},
        {"user_id": "user_1", "id": "s2"},
        {"user_id": "user_2", "id": "s3"}
    ]
    leaderboard = engine.compute_student_leaderboard(submissions)

    assert len(leaderboard) == 2
    assert leaderboard[0]["submission_count"] >= 1

def test_executive_dashboard_service():
    service = ExecutiveDashboardService()
    overview = service.get_dashboard_overview([], [], [])

    assert "analytics_overview" in overview
    assert "high_risk_queue_summary" in overview
    assert "student_leaderboard" in overview
    assert overview["system_health"] == "HEALTHY"
