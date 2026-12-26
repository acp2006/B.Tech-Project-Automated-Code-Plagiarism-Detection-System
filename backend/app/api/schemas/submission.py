from datetime import datetime
from typing import Any, Dict, List, Optional
from pydantic import BaseModel

class SubmissionResponse(BaseModel):
    id: str
    user_id: str
    filename: str
    language: str
    status: str
    created_at: datetime

    model_config = {
        "from_attributes": True
    }

class SimilarityResponse(BaseModel):
    id: str
    submission_a_id: str
    submission_b_id: str
    tokens_similarity: float
    ast_similarity: float
    total_similarity: float
    match_locations: List[Dict[str, Any]]

    model_config = {
        "from_attributes": True
    }

class DefectResponse(BaseModel):
    id: str
    rule_id: str
    category: str
    severity: str
    line_number: int
    description: str
    code_snippet: str

    model_config = {
        "from_attributes": True
    }

class AIExplanationResponse(BaseModel):
    id: str
    submission_id: str
    summary: str
    design_smells: List[Dict[str, Any]]
    refactoring_tips: List[Dict[str, Any]]
    generated_at: datetime

    model_config = {
        "from_attributes": True
    }

class AnalysisResultResponse(BaseModel):
    submission: SubmissionResponse
    defects: List[DefectResponse]
    similarity: List[SimilarityResponse]
    ai_explanation: Optional[AIExplanationResponse] = None
