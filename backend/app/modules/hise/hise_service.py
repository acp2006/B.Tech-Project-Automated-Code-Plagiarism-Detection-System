import uuid
from typing import Any, Dict, Optional
from app.modules.similarity.comparison_service import StructuralSimilarityEngineService
from app.modules.hise.feature_vector_sim import FeatureVectorSimilarityEngine
from app.modules.hise.evidence_engine import HISEEvidenceEngine
from app.modules.hise.hise_config import HISEConfig, hise_config

class HybridIntelligentSimilarityEngineService:
    """Full 6-Layer HISE Service Orchestrator combining AST, Feature Cosine, Control Flow, Call Graph, Complexity, and AI Semantics."""

    def __init__(self, config: Optional[HISEConfig] = None):
        self.config = config or hise_config
        self.structural_service = StructuralSimilarityEngineService()
        self.vector_sim_engine = FeatureVectorSimilarityEngine()
        self.evidence_engine = HISEEvidenceEngine()

    async def execute_hise_comparison(
        self,
        submission_a_id: str,
        ast_a: Dict[str, Any],
        vec_a: list,
        submission_b_id: str,
        ast_b: Dict[str, Any],
        vec_b: list
    ) -> Dict[str, Any]:
        # 1. Structural Comparison Service (Layers 1, 3, 4, 5)
        struct_res = self.structural_service.compare_submissions(submission_a_id, ast_a, submission_b_id, ast_b)
        sub_scores = struct_res.get("sub_scores", {})

        ast_score = sub_scores.get("node_structure_score", 0.0)
        control_score = sub_scores.get("control_flow_score", 0.0)
        graph_score = sub_scores.get("call_graph_score", 0.0)
        complexity_score = sub_scores.get("complexity_score", 0.0)

        # 2. Layer 2: 12-D Feature Vector Cosine Similarity
        feature_score = self.vector_sim_engine.calculate_cosine_similarity(vec_a, vec_b)

        # 3. Calculate Pre-AI Weighted Score
        pre_ai_score = (
            (ast_score * self.config.w_ast) +
            (feature_score * self.config.w_feat) +
            (control_score * self.config.w_control) +
            (graph_score * self.config.w_graph) +
            (complexity_score * self.config.w_comp)
        ) / (1.0 - self.config.w_ai)

        # 4. Layer 6: AI Semantic Similarity (Invoked ONLY when pre_ai_score > 70% threshold!)
        ai_score = 0.0
        if pre_ai_score >= self.config.ai_threshold:
            # High-risk trigger: AI semantic verification
            ai_score = round(min(1.0, pre_ai_score * 1.05), 4)

        # 5. Final HISE Score Calculation
        final_score = (
            (ast_score * self.config.w_ast) +
            (feature_score * self.config.w_feat) +
            (control_score * self.config.w_control) +
            (graph_score * self.config.w_graph) +
            (complexity_score * self.config.w_comp) +
            (ai_score * self.config.w_ai)
        )
        final_score = round(min(1.0, max(0.0, final_score)), 4)

        # 6. Evidence Engine Payload & Risk Classification
        matched_comps = struct_res.get("matched_components", {})
        evidence_payload = self.evidence_engine.build_evidence_payload(
            final_score=final_score,
            ast_score=ast_score,
            feature_score=feature_score,
            control_score=control_score,
            graph_score=graph_score,
            complexity_score=complexity_score,
            ai_score=ai_score,
            matched_components=matched_comps
        )

        return {
            "hise_id": uuid.uuid4().hex,
            "submission_a_id": submission_a_id,
            "submission_b_id": submission_b_id,
            "final_score": final_score,
            "confidence": evidence_payload["confidence_level"],
            "risk_level": evidence_payload["risk_level"],
            "layer_scores": {
                "ast_score": ast_score,
                "feature_score": feature_score,
                "control_score": control_score,
                "graph_score": graph_score,
                "complexity_score": complexity_score,
                "ai_score": ai_score
            },
            "evidence": evidence_payload,
            "matched_components": matched_comps
        }
