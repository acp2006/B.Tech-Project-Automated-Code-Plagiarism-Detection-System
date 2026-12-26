from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.domain.interfaces.repositories import IBlacklistedTokenRepository
from app.infrastructure.db.models import BlacklistedTokenDB

class BlacklistedTokenRepository(IBlacklistedTokenRepository):
    def __init__(self, db: AsyncSession):
        self.db = db

    async def blacklist_token(self, token: str) -> None:
        """Adds a token string to the blacklist registry database."""
        db_token = BlacklistedTokenDB(token=token)
        self.db.add(db_token)
        await self.db.flush()

    async def is_token_blacklisted(self, token: str) -> bool:
        """Checks if the given token has been blacklisted (revoked/logged out)."""
        result = await self.db.execute(
            select(BlacklistedTokenDB).where(BlacklistedTokenDB.token == token)
        )
        return result.scalars().first() is not None
