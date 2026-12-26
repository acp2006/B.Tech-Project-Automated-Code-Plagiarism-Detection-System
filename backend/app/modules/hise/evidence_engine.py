from typing import Any, Dict, List

class HISEEvidenceEngine:
    """Accumulates multi-dimensional evidence payloads, classifies confidence, and determines risk levels."""

    def build_evidence_payload(
        self,
        final_score: float,
        ast_score: float,
        feature_score: float,
        control_score: float,
        graph_score: float,
        complexity_score: float,
        ai_score: float,
        matched_components: Dict[str, Any]
    ) -> Dict[str, Any]:
        # 1. Confidence level classification
        score_pct = final_score * 100
        if score_pct >= 85.0:
            confidence = "VERY_HIGH"
        elif score_pct >= 70.0:
            confidence = "HIGH"
        elif score_pct >= 50.0:
            confidence = "MEDIUM"
        else:
            confidence = "LOW"

        # 2. Risk level classification
        if score_pct >= 85.0:
            risk_level = "CRITICAL"
        elif score_pct >= 70.0:
            risk_level = "HIGH"
        elif score_pct >= 50.0:
            risk_level = "MODERATE"
        else:
            risk_level = "LOW"

        matched_funcs = matched_components.get("matched_functions", [])
        matched_loops = matched_components.get("matched_loops", [])
        matched_conds = matched_components.get("matched_conditionals", [])

        evidence = {
            "overall_similarity_pct": round(score_pct, 1),
            "confidence_level": confidence,
            "risk_level": risk_level,
            "evidence_metrics": {
                "functions_matched_count": len(matched_funcs),
                "loop_structures_matched_count": len(matched_loops),
                "conditions_matched_count": len(matched_conds),
                "call_graph_match_pct": round(graph_score * 100, 1),
                "complexity_match_pct": round(complexity_score * 100, 1),
                "ast_structure_match_pct": round(ast_score * 100, 1),
                "feature_vector_cosine_pct": round(feature_score * 100, 1),
                "ai_semantic_match_pct": round(ai_score * 100, 1)
            },
            "recommendation": (
                "Critical plagiarism probability. Manual faculty evaluation required immediately."
                if risk_level in ["CRITICAL", "HIGH"] else "Standard academic similarity level."
            )
        }
        return evidence
