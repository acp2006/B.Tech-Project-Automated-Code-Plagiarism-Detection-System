from typing import Any, Dict

class AIReasoningEngine:
    """Generates natural language architectural explanations for structural similarity match results."""

    def explain_similarity(self, comparison_data: Dict[str, Any], sub_a_name: str = "Submission A", sub_b_name: str = "Submission B") -> Dict[str, Any]:
        score = comparison_data.get("similarity_score", 0.0)
        score_pct = round(score * 100, 1)
        confidence = comparison_data.get("confidence_level", "LOW")

        sub_scores = comparison_data.get("sub_scores", {})
        matched_comps = comparison_data.get("matched_components", {})

        matched_funcs_count = len(matched_comps.get("matched_functions", []))
        matched_loops_count = len(matched_comps.get("matched_loops", []))
        matched_conds_count = len(matched_comps.get("matched_conditionals", []))

        # Generate human-readable architectural reasoning paragraph
        reasoning_text = (
            f"{sub_a_name} and {sub_b_name} display a {score_pct}% structural similarity ({confidence} Confidence). "
            f"The primary matching regions encompass {matched_funcs_count} function signatures, {matched_loops_count} nested loop blocks, "
            f"and {matched_conds_count} decision branching paths. "
        )

        if score >= 0.8:
            reasoning_text += (
                "Identifier tokens and variable names have been altered; however, the underlying Abstract Syntax Tree topology, "
                "statement sequences, and control flow graphs remain nearly identical. High probability of structural plagiarism. "
                "Recommendation: Manual faculty review recommended."
            )
        elif score >= 0.6:
            reasoning_text += (
                "Substantial structural overlap detected across core algorithms. "
                "Recommendation: Review highlighted matching functions."
            )
        else:
            reasoning_text += (
                "Moderate or low structural overlap representing standard boilerplate or common algorithmic patterns."
            )

        key_matching_regions = []
        if matched_funcs_count > 0:
            key_matching_regions.append("Function & Method Structure")
        if matched_loops_count > 0:
            key_matching_regions.append("Loop Nesting Execution Sequence")
        if matched_conds_count > 0:
            key_matching_regions.append("Conditional Decision Trees")

        return {
            "title": f"Structural Similarity Analysis: {score_pct}% Match",
            "confidence_level": confidence,
            "reasoning_summary": reasoning_text,
            "key_matching_regions": key_matching_regions if key_matching_regions else ["General AST Node Topology"],
            "recommendation": "Manual faculty review recommended" if score >= 0.7 else "Standard evaluation"
        }
