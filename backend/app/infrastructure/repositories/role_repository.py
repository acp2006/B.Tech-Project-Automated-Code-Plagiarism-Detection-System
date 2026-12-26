from typing import List, Optional
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.domain.interfaces.repositories import IRoleRepository
from app.domain.models.models import Role, Permission
from app.infrastructure.db.models import RoleDB, PermissionDB

class RoleRepository(IRoleRepository):
    def __init__(self, db: AsyncSession):
        self.db = db

    def _to_domain(self, r_db: RoleDB) -> Role:
        perms = [
            Permission(id=p.id, name=p.name, description=p.description) 
            for p in r_db.permissions
        ]
        return Role(id=r_db.id, name=r_db.name, description=r_db.description, permissions=perms)

    async def get_by_name(self, name: str) -> Optional[Role]:
        result = await self.db.execute(select(RoleDB).where(RoleDB.name == name))
        r_db = result.scalars().first()
        if not r_db:
            return None
        return self._to_domain(r_db)

    async def create(self, role: Role) -> Role:
        r_db = RoleDB(
            id=role.id,
            name=role.name,
            description=role.description
        )
        # Assure permissions link in database
        for p in role.permissions:
            res = await self.db.execute(select(PermissionDB).where(PermissionDB.name == p.name))
            p_db = res.scalars().first()
            if p_db:
                r_db.permissions.append(p_db)
        
        self.db.add(r_db)
        await self.db.flush()
        return self._to_domain(r_db)

    async def list_all(self) -> List[Role]:
        result = await self.db.execute(select(RoleDB))
        roles = result.scalars().all()
        return [self._to_domain(r) for r in roles]
