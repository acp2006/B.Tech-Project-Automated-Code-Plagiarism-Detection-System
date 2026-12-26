from typing import Any, Dict, List

class NumericalVectorFingerprintBuilder:
    """Builds a 12-Dimensional numerical floating-point vector fingerprint for submission comparisons."""

    def build_feature_vector(self, dna_profile: Dict[str, Any]) -> List[float]:
        struct = dna_profile.get("structural_features", {})
        comp = dna_profile.get("complexity_features", {})
        behav = dna_profile.get("behavior_features", {})
        qual = dna_profile.get("quality_features", {})

        vector = [
            float(struct.get("functions_count", 0)),
            float(struct.get("loops_count", 0)),
            float(struct.get("conditions_count", 0)),
            float(struct.get("max_nesting_depth", 1)),
            float(comp.get("cyclomatic_complexity", 1)),
            float(comp.get("avg_function_size", 0.0)),
            float(1.0 if behav.get("has_recursion", False) else 0.0),
            float(behav.get("call_sites_count", 0)),
            float(0.0),  # Duplicate ratio
            float(qual.get("maintainability_index", 100.0)),
            float(comp.get("comment_ratio", 0.0)),
            float(comp.get("cognitive_complexity", 0))
        ]

        return [round(val, 4) for val in vector]
