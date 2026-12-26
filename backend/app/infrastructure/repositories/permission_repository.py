from typing import Optional
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.domain.interfaces.repositories import IPermissionRepository
from app.domain.models.models import Permission
from app.infrastructure.db.models import PermissionDB

class PermissionRepository(IPermissionRepository):
    def __init__(self, db: AsyncSession):
        self.db = db

    def _to_domain(self, p_db: PermissionDB) -> Permission:
        return Permission(id=p_db.id, name=p_db.name, description=p_db.description)

    async def get_by_name(self, name: str) -> Optional[Permission]:
        result = await self.db.execute(select(PermissionDB).where(PermissionDB.name == name))
        p_db = result.scalars().first()
        if not p_db:
            return None
        return self._to_domain(p_db)

    async def create(self, permission: Permission) -> Permission:
        p_db = PermissionDB(
            id=permission.id,
            name=permission.name,
            description=permission.description
        )
        self.db.add(p_db)
        await self.db.flush()
        return self._to_domain(p_db)
