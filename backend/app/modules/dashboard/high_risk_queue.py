from typing import Any, Dict, List

class HighRiskQueueManager:
    """Filters, ranks, and manages high-risk plagiarism review action queues for faculty members."""

    def filter_high_risk_cases(self, comparisons: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        high_risk_queue = []

        for comp in comparisons:
            risk = comp.get("risk_level", "LOW")
            score_pct = comp.get("final_score", 0.0) * 100

            if risk in ["CRITICAL", "HIGH"] or score_pct >= 70.0:
                high_risk_queue.append({
                    "id": comp.get("hise_id", comp.get("id", "N/A")),
                    "submission_a_id": comp.get("submission_a_id", "N/A"),
                    "submission_b_id": comp.get("submission_b_id", "N/A"),
                    "similarity_score_pct": round(score_pct, 1),
                    "confidence": comp.get("confidence", "HIGH"),
                    "risk_level": risk if risk in ["CRITICAL", "HIGH"] else "HIGH",
                    "action_required": "Manual Faculty Evaluation Recommended"
                })

        # Sort queue by similarity score descending
        high_risk_queue.sort(key=lambda x: x["similarity_score_pct"], reverse=True)
        return high_risk_queue
