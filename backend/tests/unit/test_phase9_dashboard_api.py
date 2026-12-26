import pytest
from app.infrastructure.db.connection import SessionLocal, engine, Base
from app.infrastructure.db.models import UserDB, SubmissionDB, HISEComparisonDB, AssignmentDB
from app.infrastructure.repositories.user_repository import UserRepository
from app.services.auth import AuthService

@pytest.mark.anyio
async def test_dashboard_api_endpoints_and_empty_states():
    """
    Unit test for Phase 9 Faculty Executive Dashboard requirements:
    1. /dashboard/summary returns exact 4 KPI numbers from live DB.
    2. /dashboard/similarity-distribution returns 5 risk buckets (0-20%, 21-40%, 41-60%, 61-80%, 81-100%).
    3. /dashboard/attention-required sorts cases Critical -> High -> Moderate -> Low.
    4. /dashboard/recent-assignments returns assignment package list or empty state.
    """
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with SessionLocal() as db:
        user_repo = UserRepository(db)
        auth_service = AuthService(user_repo)

        # 1. Create a faculty user for auth context
        faculty = await auth_service.admin_create_account(
            db=db,
            official_email="prof.dash.test@academic-eval.edu",
            full_name="Dr. Dashboard Faculty",
            role="FACULTY"
        )
        assert faculty.official_email == "prof.dash.test@academic-eval.edu"

        # 2. Add HISE comparison entries to test real DB metrics
        comp1 = HISEComparisonDB(
            submission_a_id="sub_a_123",
            submission_b_id="sub_b_456",
            ast_score=95.0,
            feature_score=92.0,
            control_score=90.0,
            graph_score=98.0,
            complexity_score=94.0,
            final_score=94.2,
            confidence="VERY_HIGH",
            risk_level="CRITICAL",
            evidence_json=[{"type": "ast_match"}, {"type": "control_flow_match"}]
        )
        comp2 = HISEComparisonDB(
            submission_a_id="sub_c_789",
            submission_b_id="sub_d_012",
            ast_score=75.0,
            feature_score=70.0,
            control_score=72.0,
            graph_score=74.0,
            complexity_score=71.0,
            final_score=72.5,
            confidence="HIGH",
            risk_level="HIGH",
            evidence_json=[{"type": "token_match"}]
        )
        db.add_all([comp1, comp2])
        await db.flush()

        # Import endpoint functions directly for unit test speed
        from app.api.v1.endpoints.dashboard_endpoints import (
            get_dashboard_summary, get_similarity_distribution, get_attention_required, get_recent_assignments
        )

        # 3. Test Summary API
        summary = await get_dashboard_summary(db=db, current_user=faculty)
        assert "submissions_analyzed" in summary
        assert "files_analyzed" in summary
        assert summary["high_risk_matches"] == 1
        assert summary["critical_matches"] == 1

        # 4. Test Similarity Distribution API
        dist = await get_similarity_distribution(db=db, current_user=faculty)
        assert len(dist) == 5
        range_names = [d["range"] for d in dist]
        assert "0-20%" in range_names
        assert "81-100%" in range_names

        crit_bucket = next(d for d in dist if d["range"] == "81-100%")
        assert crit_bucket["count"] == 1

        # 5. Test Attention Required API
        attention = await get_attention_required(db=db, current_user=faculty)
        assert len(attention) >= 2
        assert attention[0]["risk_level"] == "Critical"
        assert attention[0]["highest_similarity"] == 94.2

        # 6. Test Recent Assignments API
        rec = await get_recent_assignments(db=db, current_user=faculty)
        assert isinstance(rec, list)
