from typing import Any, Dict, List
from app.modules.ai.gemini_client import GeminiRestClient

class AIChatAssistantEngine:
    """Handles natural language Q&A for faculty asking questions about suspicious student submissions."""

    def __init__(self):
        self.gemini_client = GeminiRestClient()

    async def answer_faculty_query(self, user_question: str, context_submissions: List[Dict[str, Any]]) -> Dict[str, Any]:
        summary_context = ""
        for s in context_submissions[:5]:
            summary_context += f"- Submission ID: {s.get('id', 'N/A')}, File: {s.get('filename', 'N/A')}, Status: {s.get('status', 'N/A')}\n"

        prompt = f"""
        You are the AI Assistant for an Enterprise Source Code Intelligence Platform.
        Answer the following faculty member's question accurately and professionally.

        Repository Submissions Context:
        {summary_context}

        Faculty Question: "{user_question}"

        Return your answer formatted strictly as a JSON object with this exact structure:
        {{
            "answer": "Detailed technical answer explaining the repository findings, suspicious patterns, or student comparisons.",
            "suggested_actions": ["Action item 1", "Action item 2"]
        }}
        """

        res = await self.gemini_client.query_gemini(prompt)

        return {
            "question": user_question,
            "answer": res.get("answer", f"Based on repository analysis: {res.get('summary', 'No suspicious patterns found.')}"),
            "suggested_actions": res.get("suggested_actions", ["Review highest similarity matches", "Export Excel audit report"])
        }
