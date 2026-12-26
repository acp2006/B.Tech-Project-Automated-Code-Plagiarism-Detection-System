import pytest
from app.modules.hise.evidence_engine import HISEEvidenceEngine
from app.modules.similarity.comparison_service import StructuralSimilarityEngineService
from app.services.ai import AIService

def test_phase7_evidence_engine_risk_classification():
    engine = HISEEvidenceEngine()
    
    # 1. Critical risk threshold (>= 85%)
    payload_crit = engine.build_evidence_payload(
        final_score=0.92,
        ast_score=0.95,
        feature_score=0.90,
        control_score=0.91,
        graph_score=0.88,
        complexity_score=0.94,
        ai_score=0.92,
        matched_components={"matched_functions": ["sort"], "matched_loops": [1], "matched_conditionals": [1]}
    )
    assert payload_crit["risk_level"] == "CRITICAL"
    assert payload_crit["confidence_level"] == "VERY_HIGH"
    assert payload_crit["evidence_metrics"]["functions_matched_count"] == 1

    # 2. Moderate risk threshold (50% - 70%)
    payload_mod = engine.build_evidence_payload(
        final_score=0.55,
        ast_score=0.60,
        feature_score=0.50,
        control_score=0.52,
        graph_score=0.48,
        complexity_score=0.58,
        ai_score=0.0,
        matched_components={}
    )
    assert payload_mod["risk_level"] == "MODERATE"
    assert payload_mod["confidence_level"] == "MEDIUM"

@pytest.mark.anyio
async def test_phase7_deterministic_structural_intelligence_offline():
    service = AIService()
    
    code = """
    // Step 1: Initialize array and sort
    def bubble_sort(arr):
        n = len(arr)
        for i in range(n):
            for j in range(0, n - i - 1):
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
        return arr
    """
    
    res = await service.analyze_code(code, "python")
    
    assert "summary" in res
    assert res["ai_generation_likelihood"] in ["HIGH", "MEDIUM", "LOW"]
    assert "design_smells" in res
    assert "refactoring_tips" in res
    assert len(res["refactoring_tips"]) > 0

def test_phase7_structural_similarity_engine_decomposition():
    engine = StructuralSimilarityEngineService()
    
    ast_a = {
        "nodes": [{"type": "function_definition", "depth": 1}, {"type": "for_statement", "depth": 2}],
        "functions": [{"name": "compute", "params": 2, "lines": 10}],
        "loops": [{"type": "for", "depth": 1}],
        "conditionals": [{"type": "if", "depth": 2}]
    }
    
    ast_b = {
        "nodes": [{"type": "function_definition", "depth": 1}, {"type": "for_statement", "depth": 2}],
        "functions": [{"name": "calculate", "params": 2, "lines": 10}],
        "loops": [{"type": "for", "depth": 1}],
        "conditionals": [{"type": "if", "depth": 2}]
    }
    
    comp = engine.compare_submissions("sub_1", ast_a, "sub_2", ast_b)
    
    assert "similarity_score" in comp
    assert "sub_scores" in comp
    assert "node_structure_score" in comp["sub_scores"]
    assert "control_flow_score" in comp["sub_scores"]
    assert "function_match_score" in comp["sub_scores"]
    assert "call_graph_score" in comp["sub_scores"]
    assert "complexity_score" in comp["sub_scores"]
