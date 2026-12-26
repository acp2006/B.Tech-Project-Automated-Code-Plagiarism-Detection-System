from fastapi import APIRouter, Depends
from pydantic import BaseModel
from typing import List, Optional
from app.modules.analytics.analytics_service import SmartAnalyticsEngineService
from app.modules.ai.chat import AIChatAssistantEngine

router = APIRouter()
analytics_service = SmartAnalyticsEngineService()
chat_engine = AIChatAssistantEngine()

class ChatQueryRequest(BaseModel):
    question: str

@router.get("/dashboard")
def get_dashboard_analytics():
    """Returns commercial SaaS overview metrics, risk counts, and defect distributions."""
    return analytics_service.compute_dashboard_analytics(
        submissions=[],
        similarities=[],
        defects=[]
    )

@router.post("/ai/chat")
async def ask_ai_assistant(body: ChatQueryRequest):
    """Processes natural language questions from faculty regarding repository findings."""
    return await chat_engine.answer_faculty_query(
        user_question=body.question,
        context_submissions=[]
    )
