from typing import Optional
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.domain.interfaces.repositories import IAIExplanationRepository
from app.domain.models.models import AIExplanation
from app.infrastructure.db.models import AIExplanationDB

class AIExplanationRepository(IAIExplanationRepository):
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_explanation(self, explanation: AIExplanation) -> AIExplanation:
        db_exp = AIExplanationDB(
            id=explanation.id,
            submission_id=explanation.submission_id,
            summary=explanation.summary,
            design_smells=explanation.design_smells,
            refactoring_tips=explanation.refactoring_tips,
            generated_at=explanation.generated_at
        )
        self.db.add(db_exp)
        await self.db.flush()
        return explanation

    async def update_explanation(self, explanation: AIExplanation) -> AIExplanation:
        result = await self.db.execute(
            select(AIExplanationDB).where(AIExplanationDB.id == explanation.id)
        )
        rec = result.scalars().first()
        if rec:
            rec.summary = explanation.summary
            rec.design_smells = explanation.design_smells
            rec.refactoring_tips = explanation.refactoring_tips
            await self.db.flush()
        return explanation

    async def get_by_submission_id(self, submission_id: str) -> Optional[AIExplanation]:
        result = await self.db.execute(
            select(AIExplanationDB).where(AIExplanationDB.submission_id == submission_id)
        )
        rec = result.scalars().first()
        if not rec:
            return None
        return AIExplanation(
            id=rec.id,
            submission_id=rec.submission_id,
            summary=rec.summary,
            design_smells=rec.design_smells,
            refactoring_tips=rec.refactoring_tips,
            generated_at=rec.generated_at
        )
