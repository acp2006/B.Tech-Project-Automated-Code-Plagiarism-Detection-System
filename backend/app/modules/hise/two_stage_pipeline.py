from typing import Any, Dict, List, Tuple
from app.modules.hise.feature_vector_sim import FeatureVectorSimilarityEngine
from app.modules.hise.hise_config import HISEConfig

class TwoStageHISEPipeline:
    """Stage 1 Fast Filtering & Stage 2 Deep 6-Layer Scalability Pipeline."""

    def __init__(self, config: HISEConfig):
        self.config = config
        self.feature_sim_engine = FeatureVectorSimilarityEngine()

    def stage1_quick_filter(
        self,
        submission_profiles: List[Dict[str, Any]]
    ) -> List[Tuple[Dict[str, Any], Dict[str, Any], float]]:
        """Filters N*(N-1)/2 pairs using 12-D Feature Vector Cosine Similarity to isolate likely matches."""
        candidate_pairs = []
        n = len(submission_profiles)

        for i in range(n):
            for j in range(i + 1, n):
                sub_a = submission_profiles[i]
                sub_b = submission_profiles[j]

                vec_a = sub_a.get("feature_vector", [])
                vec_b = sub_b.get("feature_vector", [])

                cosine_score = self.feature_sim_engine.calculate_cosine_similarity(vec_a, vec_b)

                # Include if cosine similarity meets Stage 1 threshold
                if cosine_score >= self.config.stage1_threshold:
                    candidate_pairs.append((sub_a, sub_b, cosine_score))

        return candidate_pairs
