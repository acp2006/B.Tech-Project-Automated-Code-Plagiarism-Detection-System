from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.core.exceptions import AuthError, PermissionDeniedError
from app.infrastructure.db.connection import get_db
from app.infrastructure.repositories.user_repository import UserRepository
from app.infrastructure.repositories.token_repository import BlacklistedTokenRepository
from app.services.auth import AuthService
from app.domain.models.models import User

oauth2_scheme = OAuth2PasswordBearer(tokenUrl=f"{settings.API_V1_STR}/auth/login")

async def get_user_repository(db: AsyncSession = Depends(get_db)) -> UserRepository:
    return UserRepository(db)

async def get_token_repository(db: AsyncSession = Depends(get_db)) -> BlacklistedTokenRepository:
    return BlacklistedTokenRepository(db)

async def get_auth_service(user_repo: UserRepository = Depends(get_user_repository)) -> AuthService:
    return AuthService(user_repo)

async def get_current_user(
    token: str = Depends(oauth2_scheme),
    user_service: AuthService = Depends(get_auth_service),
    token_repo: BlacklistedTokenRepository = Depends(get_token_repository)
) -> User:
    """Authenticates JWT request tokens, checks session revocation blacklist, and resolves user entity."""
    try:
        # Validate that the token has not been revoked (blacklisted during logout)
        if await token_repo.is_token_blacklisted(token):
            raise AuthError(detail="Token has been blacklisted / logged out")

        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        
        # Enforce that refresh tokens cannot be used to hit standard authenticated endpoints
        if payload.get("type") != "access":
            raise AuthError(detail="Invalid token purpose: access token required")

        user_id: str = payload.get("sub")
        if user_id is None:
            raise AuthError(detail="Could not validate session identity credentials")
    except JWTError:
        raise AuthError(detail="Expired or invalid authentication session token")
        
    user = await user_service.get_user_by_id(user_id)
    if not user:
        raise AuthError(detail="User account not found or has been deactivated")
    if user and user.role.upper() == "STUDENT":
        raise PermissionDeniedError(detail="Students are not authorized to access this institutional faculty platform.")
    return user

async def get_current_faculty(
    current_user: User = Depends(get_current_user)
) -> User:
    """Restricts API endpoint to FACULTY or ADMIN accounts."""
    if current_user.role not in ["FACULTY", "ADMIN", "HOD", "OFFICIAL"]:
        raise PermissionDeniedError(detail="Operation requires Faculty or Official privileges")
    return current_user

async def get_current_admin(
    current_user: User = Depends(get_current_user)
) -> User:
    """Restricts API endpoint exclusively to ADMIN accounts."""
    if current_user.role != "ADMIN":
        raise PermissionDeniedError(detail="Operation requires Admin privileges")
    return current_user
