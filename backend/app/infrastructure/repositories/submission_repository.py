from typing import List, Optional
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.domain.interfaces.repositories import ISubmissionRepository
from app.domain.models.models import Submission
from app.infrastructure.db.models import SubmissionDB

class SubmissionRepository(ISubmissionRepository):
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_id(self, submission_id: str) -> Optional[Submission]:
        result = await self.db.execute(select(SubmissionDB).where(SubmissionDB.id == submission_id))
        sub_db = result.scalars().first()
        if not sub_db:
            return None
        return Submission(
            id=sub_db.id,
            user_id=sub_db.user_id,
            filename=sub_db.filename,
            file_path=sub_db.file_path,
            language=sub_db.language,
            ast_json=sub_db.ast_json,
            status=sub_db.status,
            created_at=sub_db.created_at
        )

    async def list_all(self, user_id: Optional[str] = None) -> List[Submission]:
        query = select(SubmissionDB)
        if user_id:
            query = query.where(SubmissionDB.user_id == user_id)
        result = await self.db.execute(query.order_by(SubmissionDB.created_at.desc()))
        submissions = result.scalars().all()
        return [
            Submission(
                id=sub.id,
                user_id=sub.user_id,
                filename=sub.filename,
                file_path=sub.file_path,
                language=sub.language,
                ast_json=sub.ast_json,
                status=sub.status,
                created_at=sub.created_at
            )
            for sub in submissions
        ]

    async def get_by_filename(self, user_id: str, filename: str) -> Optional[Submission]:
        query = select(SubmissionDB).where(
            SubmissionDB.user_id == user_id,
            SubmissionDB.filename == filename
        )
        result = await self.db.execute(query)
        sub_db = result.scalars().first()
        if not sub_db:
            return None
        return Submission(
            id=sub_db.id,
            user_id=sub_db.user_id,
            filename=sub_db.filename,
            file_path=sub_db.file_path,
            language=sub_db.language,
            ast_json=sub_db.ast_json,
            status=sub_db.status,
            created_at=sub_db.created_at
        )

    async def create(self, submission: Submission) -> Submission:
        sub_db = SubmissionDB(
            id=submission.id,
            user_id=submission.user_id,
            filename=submission.filename,
            file_path=submission.file_path,
            language=submission.language,
            ast_json=submission.ast_json,
            status=submission.status,
            created_at=submission.created_at
        )
        self.db.add(sub_db)
        await self.db.flush()
        return submission

    async def update(self, submission: Submission) -> Submission:
        result = await self.db.execute(select(SubmissionDB).where(SubmissionDB.id == submission.id))
        sub_db = result.scalars().first()
        if sub_db:
            sub_db.filename = submission.filename
            sub_db.file_path = submission.file_path
            sub_db.language = submission.language
            sub_db.ast_json = submission.ast_json
            sub_db.status = submission.status
            await self.db.flush()
        return submission

    async def delete(self, submission_id: str) -> bool:
        result = await self.db.execute(select(SubmissionDB).where(SubmissionDB.id == submission_id))
        sub_db = result.scalars().first()
        if sub_db:
            await self.db.delete(sub_db)
            await self.db.flush()
            return True
        return False

    async def delete_all(self, user_id: Optional[str] = None) -> int:
        query = select(SubmissionDB)
        if user_id:
            query = query.where(SubmissionDB.user_id == user_id)
        result = await self.db.execute(query)
        subs = result.scalars().all()
        count = len(subs)
        for s in subs:
            await self.db.delete(s)
        await self.db.flush()
        return count

