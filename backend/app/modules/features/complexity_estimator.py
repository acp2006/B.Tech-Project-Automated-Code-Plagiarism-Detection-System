from typing import Any, Dict

class AlgorithmicComplexityEstimator:
    """Estimates Time Complexity (O(1), O(N), O(N^2), O(N^3), O(2^N)) and Space Complexity from AST structures."""

    def estimate_complexity(self, ast: Dict[str, Any], max_loop_depth: int, has_recursion: bool) -> Dict[str, Any]:
        # Time complexity estimation heuristic
        if has_recursion and max_loop_depth >= 1:
            time_complexity = "O(2^N)"
            time_risk = "HIGH"
        elif max_loop_depth >= 3:
            time_complexity = "O(N^3)"
            time_risk = "HIGH"
        elif max_loop_depth == 2:
            time_complexity = "O(N^2)"
            time_risk = "MEDIUM"
        elif max_loop_depth == 1:
            time_complexity = "O(N)"
            time_risk = "LOW"
        else:
            time_complexity = "O(1)"
            time_risk = "LOW"

        # Space complexity estimation heuristic
        if has_recursion:
            space_complexity = "O(N) [Call Stack]"
        elif max_loop_depth >= 2:
            space_complexity = "O(N) or O(N^2)"
        else:
            space_complexity = "O(1)"

        return {
            "estimated_time_complexity": time_complexity,
            "estimated_space_complexity": space_complexity,
            "time_risk_level": time_risk,
            "max_loop_depth": max_loop_depth,
            "has_recursion": has_recursion
        }
