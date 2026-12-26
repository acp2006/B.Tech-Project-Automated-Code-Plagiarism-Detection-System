from typing import Dict, Any

class ConfigurableScorer:
    """Stage 7 & Stage 8: Weighted Similarity Scorer and Confidence Classifier Engine."""

    def __init__(
        self,
        weight_node_structure: float = 0.40,
        weight_function_match: float = 0.20,
        weight_control_flow: float = 0.20,
        weight_call_graph: float = 0.10,
        weight_complexity_delta: float = 0.10
    ):
        self.w_node = weight_node_structure
        self.w_func = weight_function_match
        self.w_control = weight_control_flow
        self.w_call = weight_call_graph
        self.w_comp = weight_complexity_delta

    def calculate_total_score(
        self,
        node_score: float,
        func_score: float,
        control_score: float,
        call_score: float,
        complexity_score: float
    ) -> float:
        total = (
            (node_score * self.w_node) +
            (func_score * self.w_func) +
            (control_score * self.w_control) +
            (call_score * self.w_call) +
            (complexity_score * self.w_comp)
        )
        return round(min(1.0, max(0.0, total)), 4)

    def classify_confidence(self, score: float) -> str:
        pct = score * 100
        if pct >= 80.0:
            return "VERY_HIGH"
        elif pct >= 60.0:
            return "HIGH"
        elif pct >= 40.0:
            return "MEDIUM"
        else:
            return "LOW"
