from typing import List, Optional
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession
from app.domain.interfaces.repositories import IUserRepository
from app.domain.models.models import User, Role, Permission
from app.infrastructure.db.models import UserDB, RoleDB

class UserRepository(IUserRepository):
    def __init__(self, db: AsyncSession):
        self.db = db

    def _to_domain(self, user_db: UserDB) -> User:
        roles = []
        raw_roles = user_db.__dict__.get("roles", []) or []
        for r in raw_roles:
            raw_perms = r.__dict__.get("permissions", []) or []
            perms = [
                Permission(id=p.id, name=p.name, description=getattr(p, 'description', None)) 
                for p in raw_perms
            ]
            roles.append(Role(id=r.id, name=r.name, description=getattr(r, 'description', None), permissions=perms))

        
        return User(
            id=user_db.id,
            email=user_db.email,
            hashed_password=user_db.hashed_password,
            first_name=user_db.first_name,
            last_name=user_db.last_name,
            full_name=user_db.full_name,
            official_email=user_db.official_email or user_db.email,
            mobile_number=user_db.mobile_number,
            department=user_db.department,
            designation=user_db.designation,
            role=user_db.role,
            status=user_db.status or "ACTIVE",
            email_verified=user_db.email_verified or False,
            first_login=user_db.first_login if user_db.first_login is not None else False,
            created_at=user_db.created_at,
            updated_at=user_db.updated_at,
            last_login=user_db.last_login,
            roles=roles
        )


    async def get_by_id(self, user_id: str) -> Optional[User]:
        result = await self.db.execute(select(UserDB).options(selectinload(UserDB.roles)).where(UserDB.id == user_id))
        user_db = result.scalars().first()
        if not user_db:
            return None
        return self._to_domain(user_db)

    async def get_by_email(self, email: str) -> Optional[User]:
        result = await self.db.execute(select(UserDB).options(selectinload(UserDB.roles)).where(UserDB.email == email))
        user_db = result.scalars().first()
        if not user_db:
            return None
        return self._to_domain(user_db)

    async def list_all(self, skip: int = 0, limit: int = 100) -> List[User]:
        result = await self.db.execute(
            select(UserDB).options(selectinload(UserDB.roles)).order_by(UserDB.created_at.desc()).offset(skip).limit(limit)
        )
        users = result.scalars().all()
        return [self._to_domain(u) for u in users]


    async def create(self, user: User) -> User:
        user_db = UserDB(
            id=user.id,
            email=user.email,
            hashed_password=user.hashed_password,
            first_name=user.first_name,
            last_name=user.last_name,
            full_name=user.full_name,
            official_email=user.official_email or user.email,
            mobile_number=user.mobile_number,
            department=user.department,
            designation=user.designation,
            role=user.role,
            status=user.status,
            email_verified=user.email_verified,
            first_login=user.first_login,
            created_at=user.created_at
        )
        # Fetch matching default DB Role to associate
        result = await self.db.execute(select(RoleDB).where(RoleDB.name == user.role))
        db_role = result.scalars().first()
        if db_role:
            user_db.roles.append(db_role)
            
        self.db.add(user_db)
        await self.db.flush()
        return self._to_domain(user_db)

    async def update(self, user: User) -> User:
        result = await self.db.execute(select(UserDB).where(UserDB.id == user.id))
        user_db = result.scalars().first()
        if user_db:
            user_db.email = user.email
            user_db.hashed_password = user.hashed_password
            user_db.first_name = user.first_name
            user_db.last_name = user.last_name
            user_db.full_name = user.full_name
            user_db.official_email = user.official_email or user.email
            user_db.mobile_number = user.mobile_number
            user_db.department = user.department
            user_db.designation = user.designation
            user_db.role = user.role
            user_db.status = user.status
            user_db.email_verified = user.email_verified
            user_db.first_login = user.first_login
            user_db.last_login = user.last_login
            
            # Re-fetch and sync roles
            user_db.roles.clear()
            role_result = await self.db.execute(select(RoleDB).where(RoleDB.name == user.role))
            db_role = role_result.scalars().first()
            if db_role:
                user_db.roles.append(db_role)

            await self.db.flush()
            return self._to_domain(user_db)
        raise ValueError(f"User with id {user.id} not found")


    async def delete(self, user_id: str) -> bool:
        result = await self.db.execute(select(UserDB).where(UserDB.id == user_id))
        user_db = result.scalars().first()
        if user_db:
            await self.db.delete(user_db)
            await self.db.flush()
            return True
        return False
