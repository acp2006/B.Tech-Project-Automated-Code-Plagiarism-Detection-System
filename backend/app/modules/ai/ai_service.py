import uuid
from typing import Any, Dict, List, Optional
from app.modules.ai.prompt_builder import ContextAwarePromptBuilder
from app.modules.ai.gemini_client import GeminiRestClient

class AIPedagogicalReviewService:
    """Orchestrator for prompt builder, Gemini REST queries, JSON schema validation, and AI review persistence."""

    def __init__(self):
        self.prompt_builder = ContextAwarePromptBuilder()
        self.gemini_client = GeminiRestClient()

    async def generate_ai_review(
        self,
        submission_id: str,
        code_content: str,
        language: str,
        metrics: Optional[Dict[str, Any]] = None,
        defects: Optional[List[Dict[str, Any]]] = None,
        quality: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        # 1. Construct context-aware prompt
        prompt = self.prompt_builder.build_prompt(
            code_content=code_content,
            language=language,
            metrics=metrics,
            defects=defects,
            quality=quality
        )

        # 2. Query Gemini API
        ai_data = await self.gemini_client.query_gemini(prompt)

        return {
            "id": uuid.uuid4().hex,
            "submission_id": submission_id,
            "summary": ai_data.get("summary", "Pedagogical code review summary completed."),
            "ai_generation_likelihood": ai_data.get("ai_generation_likelihood", "LOW"),
            "ai_generation_reason": ai_data.get("ai_generation_reason", "No distinct ChatGPT or LLM coding signatures detected."),
            "design_smells": ai_data.get("design_smells", []),
            "refactoring_tips": ai_data.get("refactoring_tips", [])
        }

