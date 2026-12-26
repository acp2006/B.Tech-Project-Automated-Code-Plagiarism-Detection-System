from typing import List
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.domain.interfaces.repositories import ISimilarityRepository
from app.domain.models.models import SimilarityResult
from app.infrastructure.db.models import SimilarityResultDB

class SimilarityRepository(ISimilarityRepository):
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_similarity_record(self, result: SimilarityResult) -> SimilarityResult:
        db_record = SimilarityResultDB(
            id=result.id,
            submission_a_id=result.submission_a_id,
            submission_b_id=result.submission_b_id,
            tokens_similarity=result.tokens_similarity,
            ast_similarity=result.ast_similarity,
            total_similarity=result.total_similarity,
            match_locations=result.match_locations
        )
        self.db.add(db_record)
        await self.db.flush()
        return result

    async def get_similarity_for_submission(self, submission_id: str) -> List[SimilarityResult]:
        result = await self.db.execute(
            select(SimilarityResultDB).where(
                (SimilarityResultDB.submission_a_id == submission_id) |
                (SimilarityResultDB.submission_b_id == submission_id)
            ).order_by(SimilarityResultDB.total_similarity.desc())
        )
        records = result.scalars().all()
        return [
            SimilarityResult(
                id=rec.id,
                submission_a_id=rec.submission_a_id,
                submission_b_id=rec.submission_b_id,
                tokens_similarity=rec.tokens_similarity,
                ast_similarity=rec.ast_similarity,
                total_similarity=rec.total_similarity,
                match_locations=rec.match_locations
            )
            for rec in records
        ]
