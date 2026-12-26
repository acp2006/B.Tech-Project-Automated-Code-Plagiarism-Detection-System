from typing import List
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.domain.interfaces.repositories import IDefectRepository
from app.domain.models.models import Defect
from app.infrastructure.db.models import DefectDB

class DefectRepository(IDefectRepository):
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_defect(self, defect: Defect) -> Defect:
        db_defect = DefectDB(
            id=defect.id,
            submission_id=defect.submission_id,
            rule_id=defect.rule_id,
            category=defect.category,
            severity=defect.severity,
            line_number=defect.line_number,
            description=defect.description,
            code_snippet=defect.code_snippet
        )
        self.db.add(db_defect)
        await self.db.flush()
        return defect

    async def get_defects_by_submission(self, submission_id: str) -> List[Defect]:
        result = await self.db.execute(
            select(DefectDB).where(DefectDB.submission_id == submission_id).order_by(DefectDB.line_number.asc())
        )
        records = result.scalars().all()
        return [
            Defect(
                id=rec.id,
                submission_id=rec.submission_id,
                rule_id=rec.rule_id,
                category=rec.category,
                severity=rec.severity,
                line_number=rec.line_number,
                description=rec.description,
                code_snippet=rec.code_snippet
            )
            for rec in records
        ]
