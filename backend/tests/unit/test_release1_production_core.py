import pytest
from app.modules.cache.hash_cache import SmartHashCacheEngine
from app.modules.admin.system_health import SystemHealthDiagnosticsEngine
from app.api.v1.endpoints.assignments import create_assignment, AssignmentCreate

def test_smart_hash_cache_engine():
    engine = SmartHashCacheEngine()
    content = b"def main(): print('hello world')"
    sha256_hash = engine.compute_sha256(content)

    assert len(sha256_hash) == 64
    engine.store_cached_analysis(sha256_hash, {"status": "SUCCESS", "defects_count": 0})
    cached = engine.get_cached_analysis(sha256_hash)

    assert cached is not None
    assert cached["status"] == "SUCCESS"

def test_system_health_diagnostics_engine():
    engine = SystemHealthDiagnosticsEngine()
    report = engine.get_system_health_report()

    assert report["status"] == "HEALTHY"
    assert "system_metrics" in report
    assert "engine_statuses" in report
    assert report["engine_statuses"]["ast_tree_sitter_parser"] == "ONLINE"

def test_assignment_creation():
    body = AssignmentCreate(
        title="Assignment 4: Dynamic Programming & Bellman-Ford",
        course_code="CSE3001",
        semester="Fall 2026",
        subject="Design & Analysis of Algorithms",
        language="python",
        max_marks=100
    )
    res = create_assignment(body)

    assert res["title"] == "Assignment 4: Dynamic Programming & Bellman-Ford"
    assert res["course_code"] == "CSE3001"
    assert res["status"] == "ACTIVE"
