import math
from typing import Dict, Any

class MaintainabilityIndexEngine:
    """Calculates standardized 0-100 Maintainability Index scores based on Halstead Volume, Cyclomatic Complexity, LOC, and Comment Ratio."""

    def calculate_maintainability_index(
        self,
        lines_of_code: int,
        cyclomatic_complexity: int,
        comment_ratio: float,
        total_nodes: int
    ) -> Dict[str, Any]:
        loc = max(1, lines_of_code)
        cc = max(1, cyclomatic_complexity)
        
        # Estimate Halstead Volume based on AST total node count
        volume = max(1.0, total_nodes * math.log2(max(2, total_nodes)))

        # Standard Maintainability Index Formula
        # MI = max(0, (171 - 5.2 * ln(Volume) - 0.23 * Cyclomatic - 16.2 * ln(LOC) + 50 * sin(sqrt(2.4 * CommentRatio))) * 100 / 171)
        comment_pct = min(1.0, max(0.0, comment_ratio))
        comment_boost = 50.0 * math.sin(math.sqrt(2.4 * comment_pct))

        raw_mi = 171.0 - (5.2 * math.log(volume)) - (0.23 * cc) - (16.2 * math.log(loc)) + comment_boost
        normalized_mi = round(max(0.0, min(100.0, (raw_mi * 100.0) / 171.0)), 2)

        # Quality Classification
        if normalized_mi >= 80.0:
            grade = "EXCELLENT"
        elif normalized_mi >= 65.0:
            grade = "GOOD"
        elif normalized_mi >= 50.0:
            grade = "MODERATE"
        else:
            grade = "POOR"

        return {
            "maintainability_index": normalized_mi,
            "quality_grade": grade,
            "halstead_volume_estimate": round(volume, 2),
            "cyclomatic_complexity": cc,
            "lines_of_code": loc,
            "comment_ratio": comment_pct
        }
