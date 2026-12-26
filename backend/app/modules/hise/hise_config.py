from typing import Dict, Any

class HISEConfig:
    """Configurable weight parameters and thresholds for the Hybrid Intelligent Similarity Engine (HISE)."""

    def __init__(
        self,
        weight_ast: float = 0.30,
        weight_feature_vector: float = 0.20,
        weight_control_flow: float = 0.20,
        weight_call_graph: float = 0.15,
        weight_complexity: float = 0.05,
        weight_ai_semantic: float = 0.10,
        ai_trigger_threshold: float = 0.70,
        stage1_filter_threshold: float = 0.35
    ):
        self.w_ast = weight_ast
        self.w_feat = weight_feature_vector
        self.w_control = weight_control_flow
        self.w_graph = weight_call_graph
        self.w_comp = weight_complexity
        self.w_ai = weight_ai_semantic

        self.ai_threshold = ai_trigger_threshold
        self.stage1_threshold = stage1_filter_threshold

    def to_dict(self) -> Dict[str, Any]:
        return {
            "weights": {
                "ast": self.w_ast,
                "feature_vector": self.w_feat,
                "control_flow": self.w_control,
                "call_graph": self.w_graph,
                "complexity": self.w_comp,
                "ai_semantic": self.w_ai
            },
            "thresholds": {
                "ai_trigger_threshold": self.ai_threshold,
                "stage1_filter_threshold": self.stage1_threshold
            }
        }

hise_config = HISEConfig()
