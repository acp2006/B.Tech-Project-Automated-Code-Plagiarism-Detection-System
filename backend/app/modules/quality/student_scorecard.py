from typing import Any, Dict

class StudentScorecardEngine:
    """Calculates student code quality ratings (0-100) covering Readability, Maintainability, Complexity, Performance, and Security."""

    def generate_student_scorecard(
        self,
        submission_id: str,
        filename: str,
        metrics: Dict[str, Any],
        quality: Dict[str, Any]
    ) -> Dict[str, Any]:
        mi_score = quality.get("maintainability_index", 85.0)
        cognitive_cc = quality.get("cognitive_complexity", 2)
        comment_ratio = metrics.get("comment_ratio", 0.15)
        defects_count = quality.get("defect_count", 0)

        # 1. Component Rating Calculations
        readability_score = min(100.0, round(70.0 + (comment_ratio * 150.0), 1))
        maintainability_score = round(mi_score, 1)

        if cognitive_cc > 8:
            complexity_level = "High"
        elif cognitive_cc > 4:
            complexity_level = "Medium"
        else:
            complexity_level = "Low"

        performance_rating = "Excellent" if metrics.get("max_depth", 1) <= 3 else "Good"
        security_rating = "Good" if defects_count == 0 else "Moderate Risk"

        best_practices_pct = max(60.0, round(100.0 - (defects_count * 8.0), 1))
        overall_quality_score = round((maintainability_score * 0.4) + (readability_score * 0.3) + (best_practices_pct * 0.3), 1)

        # 2. Plain-language AI Student Feedback
        ai_feedback = (
            f"Your code for '{filename}' is clean and well-organized with an overall quality score of {overall_quality_score}/100. "
            f"Readability is rated at {readability_score}% and Maintainability is {maintainability_score}%. "
        )

        if defects_count > 0:
            ai_feedback += f"Addressing the {defects_count} flagged defect item(s) will further improve best practice compliance."
        else:
            ai_feedback += "The main improvement area is maintaining single responsibility in helper methods and keeping nesting levels low."

        return {
            "submission_id": submission_id,
            "filename": filename,
            "overall_quality_score": overall_quality_score,
            "component_ratings": {
                "maintainability": maintainability_score,
                "readability": readability_score,
                "complexity": complexity_level,
                "performance": performance_rating,
                "security": security_rating,
                "best_practices_pct": best_practices_pct
            },
            "ai_student_summary": ai_feedback,
            "suggested_improvements": [
                "Maintain low nesting depth (< 3 levels) in loop structures.",
                "Ensure all declared variables are consumed within local scope.",
                "Add inline function documentation for complex algorithms."
            ]
        }
