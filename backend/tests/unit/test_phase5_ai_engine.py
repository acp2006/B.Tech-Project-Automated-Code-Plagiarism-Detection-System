import pytest
from app.modules.ai.prompt_builder import ContextAwarePromptBuilder
from app.modules.ai.gemini_client import GeminiRestClient
from app.modules.ai.ai_service import AIPedagogicalReviewService

def test_context_aware_prompt_builder():
    builder = ContextAwarePromptBuilder()
    prompt = builder.build_prompt(
        code_content="def add(a, b): return a + b",
        language="Python",
        metrics={"lines_of_code": 1, "cyclomatic_complexity": 1},
        defects=[{"line_number": 1, "severity": "LOW", "description": "Minor smell"}],
        quality={"maintainability_index": 85.0, "quality_grade": "EXCELLENT"}
    )
    assert "Python" in prompt
    assert "def add(a, b):" in prompt
    assert "Maintainability Index" in prompt
    assert "Detected Code Defect Items" in prompt

@pytest.mark.anyio
async def test_gemini_rest_client_offline():
    client = GeminiRestClient()
    res = await client.query_gemini("test prompt")
    assert "summary" in res
    assert "design_smells" in res
    assert "refactoring_tips" in res
    assert len(res["design_smells"]) > 0

@pytest.mark.anyio
async def test_ai_pedagogical_review_service():
    service = AIPedagogicalReviewService()
    review = await service.generate_ai_review(
        submission_id="sub_test_123",
        code_content="def square(x): return x * x",
        language="Python"
    )
    assert review["submission_id"] == "sub_test_123"
    assert "summary" in review
    assert "design_smells" in review
    assert "refactoring_tips" in review
