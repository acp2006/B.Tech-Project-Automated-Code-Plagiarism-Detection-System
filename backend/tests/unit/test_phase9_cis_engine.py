import pytest
from app.modules.quality.cis_engine import CodeIntelligenceScoreEngine

def test_calculate_cis_score():
    engine = CodeIntelligenceScoreEngine()
    result = engine.calculate_cis_score(
        ast_structure_score=0.90,
        mi_score=95.0,
        comment_ratio=0.15,
        cognitive_cc=2,
        defects_count=0,
        max_depth=2,
        hise_similarity_pct=78.4
    )

    assert result["overall_cis_score"] >= 80.0
    assert result["executive_verdict"]["plagiarism_risk"] == "High"
    assert result["executive_verdict"]["maintainability"] == "Excellent"
    assert result["executive_verdict"]["recommended_action"] == "Manual Faculty Review Required"
    assert "category_scores" in result
    assert result["category_scores"]["structural_quality"] == 90.0
