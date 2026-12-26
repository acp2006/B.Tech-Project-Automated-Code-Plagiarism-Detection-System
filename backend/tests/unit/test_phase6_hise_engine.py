import pytest
from app.modules.hise.hise_config import HISEConfig
from app.modules.hise.feature_vector_sim import FeatureVectorSimilarityEngine
from app.modules.hise.two_stage_pipeline import TwoStageHISEPipeline
from app.modules.hise.evidence_engine import HISEEvidenceEngine
from app.modules.hise.hise_service import HybridIntelligentSimilarityEngineService

def test_feature_vector_cosine_similarity():
    engine = FeatureVectorSimilarityEngine()
    vec_a = [1.0, 2.0, 3.0, 4.0]
    vec_b = [1.0, 2.0, 3.0, 4.0]
    vec_c = [0.0, 0.0, 0.0, 0.0]

    assert engine.calculate_cosine_similarity(vec_a, vec_b) == 1.0
    assert engine.calculate_cosine_similarity(vec_a, vec_c) == 0.0

def test_two_stage_hise_pipeline():
    config = HISEConfig(stage1_filter_threshold=0.50)
    pipeline = TwoStageHISEPipeline(config)

    sub_a = {"id": "sub_a", "feature_vector": [1.0, 2.0, 3.0, 4.0]}
    sub_b = {"id": "sub_b", "feature_vector": [1.0, 2.0, 3.0, 4.0]}
    sub_c = {"id": "sub_c", "feature_vector": [-1.0, 0.0, 0.0, 0.0]}

    candidates = pipeline.stage1_quick_filter([sub_a, sub_b, sub_c])

    assert len(candidates) >= 1
    assert candidates[0][0]["id"] == "sub_a"
    assert candidates[0][1]["id"] == "sub_b"

def test_hise_evidence_engine():
    engine = HISEEvidenceEngine()
    evidence = engine.build_evidence_payload(
        final_score=0.92,
        ast_score=0.90,
        feature_score=0.95,
        control_score=0.91,
        graph_score=0.96,
        complexity_score=0.98,
        ai_score=0.93,
        matched_components={"matched_functions": [1, 2, 3], "matched_loops": [1], "matched_conditionals": [1]}
    )

    assert evidence["confidence_level"] == "VERY_HIGH"
    assert evidence["risk_level"] == "CRITICAL"
    assert evidence["evidence_metrics"]["functions_matched_count"] == 3

@pytest.mark.anyio
async def test_hybrid_intelligent_similarity_engine_service():
    service = HybridIntelligentSimilarityEngineService()
    ast_a = {"type": "module", "start_line": 1, "end_line": 5, "children": []}
    ast_b = {"type": "module", "start_line": 1, "end_line": 5, "children": []}

    vec_a = [1.0, 2.0, 3.0, 4.0, 5.0, 10.0, 0.0, 4.0, 0.0, 90.0, 0.1, 2.0]
    vec_b = [1.0, 2.0, 3.0, 4.0, 5.0, 10.0, 0.0, 4.0, 0.0, 90.0, 0.1, 2.0]

    hise_res = await service.execute_hise_comparison("sub_a", ast_a, vec_a, "sub_b", ast_b, vec_b)

    assert hise_res["final_score"] >= 0.70
    assert hise_res["confidence"] in ["VERY_HIGH", "HIGH"]
    assert "evidence" in hise_res
    assert "layer_scores" in hise_res
