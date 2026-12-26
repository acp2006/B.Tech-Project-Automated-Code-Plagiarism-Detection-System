from typing import Any, Dict, List
from app.modules.features.complexity_estimator import AlgorithmicComplexityEstimator

class ProgramDNAFeatureExtractor:
    """Extracts Program DNA features covering Structural, Complexity, Behavior, Quality, and Performance profiles."""

    def __init__(self):
        self.complexity_estimator = AlgorithmicComplexityEstimator()

    def extract_program_dna(self, ast: Dict[str, Any], code_content: str, metrics: Dict[str, Any], quality: Dict[str, Any]) -> Dict[str, Any]:
        lines = code_content.splitlines()

        # Structural & Behavior tracking
        functions_count = metrics.get("number_of_functions", 0)
        loops_count = metrics.get("number_of_loops", 0)
        conds_count = metrics.get("number_of_conditions", 0)
        classes_count = metrics.get("number_of_classes", 0)

        max_loop_nesting = 0
        has_recursion = False
        call_sites_count = 0

        def traverse(node: Dict[str, Any], current_loop_depth: int = 0):
            nonlocal max_loop_nesting, has_recursion, call_sites_count
            node_type = node.get("type", "")

            is_loop = node_type in ["for_statement", "while_statement", "for_in_statement", "do_statement"]
            nesting = current_loop_depth + 1 if is_loop else current_loop_depth
            if nesting > max_loop_nesting:
                max_loop_nesting = nesting

            if node_type in ["call_expression", "call", "method_invocation"]:
                call_sites_count += 1

            for child in node.get("children", []):
                traverse(child, nesting)

        traverse(ast)

        # Estimate performance complexity
        perf = self.complexity_estimator.estimate_complexity(ast, max_loop_nesting, has_recursion)

        return {
            "structural_features": {
                "functions_count": functions_count,
                "classes_count": classes_count,
                "loops_count": loops_count,
                "conditions_count": conds_count,
                "max_nesting_depth": metrics.get("max_depth", 1)
            },
            "complexity_features": {
                "cyclomatic_complexity": metrics.get("cyclomatic_complexity", 1),
                "cognitive_complexity": quality.get("cognitive_complexity", 0),
                "lines_of_code": metrics.get("lines_of_code", len(lines)),
                "comment_ratio": metrics.get("comment_ratio", 0.0),
                "avg_function_size": metrics.get("avg_function_size", 0.0)
            },
            "behavior_features": {
                "call_sites_count": call_sites_count,
                "max_loop_nesting": max_loop_nesting,
                "has_recursion": has_recursion
            },
            "quality_features": {
                "maintainability_index": quality.get("maintainability_index", 100.0),
                "quality_grade": quality.get("quality_grade", "EXCELLENT"),
                "defect_count": quality.get("defect_count", 0)
            },
            "performance_features": perf
        }
