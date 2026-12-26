import uuid
from typing import Any, Dict
from app.modules.features.feature_extractor import ProgramDNAFeatureExtractor
from app.modules.features.vector_builder import NumericalVectorFingerprintBuilder

class FeatureExtractionEngineService:
    """Orchestrator for Program DNA extraction and 12-Dimensional numerical vector fingerprinting."""

    def __init__(self):
        self.extractor = ProgramDNAFeatureExtractor()
        self.vector_builder = NumericalVectorFingerprintBuilder()

    def generate_feature_profile(
        self,
        submission_id: str,
        ast: Dict[str, Any],
        code_content: str,
        metrics: Dict[str, Any],
        quality: Dict[str, Any]
    ) -> Dict[str, Any]:
        dna_profile = self.extractor.extract_program_dna(ast, code_content, metrics, quality)
        vector = self.vector_builder.build_feature_vector(dna_profile)

        return {
            "feature_id": uuid.uuid4().hex,
            "submission_id": submission_id,
            "program_dna": dna_profile,
            "feature_vector": vector,
            "dimensions_count": len(vector)
        }
