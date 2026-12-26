import uuid
import secrets
from datetime import datetime, timezone
from typing import List, Optional
from jose import JWTError
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.interfaces.repositories import IUserRepository, IBlacklistedTokenRepository
from app.domain.models.models import User
from app.core.security import get_password_hash, verify_password, decode_token, create_access_token
from app.core.exceptions import AuthError, BadRequestError, NotFoundError, PermissionDeniedError
from app.services.otp_service import OTPService
from app.services.email_service import EmailService

class AuthService:
    def __init__(self, user_repo: IUserRepository):
        self.user_repo = user_repo
        self.otp_service = OTPService()
        self.email_service = EmailService()

    async def admin_create_account(
        self,
        db: AsyncSession,
        official_email: str,
        full_name: str,
        password: Optional[str] = None,
        mobile_number: Optional[str] = None,
        department: Optional[str] = None,
        designation: Optional[str] = None,
        role: str = "FACULTY"
    ) -> User:
        """
        Administrator workflow for creating faculty/official accounts.
        Enforces non-student role, sets status=INVITED, generates activation OTP, and dispatches activation email.
        """
        role = role.upper().strip()
        if role == "STUDENT":
            raise AuthError(detail="Student accounts are not supported on this platform.")

        official_email = official_email.lower().strip()
        existing_user = await self.user_repo.get_by_email(official_email)
        if existing_user:
            raise BadRequestError(detail="An account with this official email already exists.")

        # Split full name into first and last name for compatibility
        parts = full_name.strip().split(" ", 1)
        first_name = parts[0]
        last_name = parts[1] if len(parts) > 1 else ""

        # If Admin explicitly provided an initial password, set account ACTIVE immediately
        if password and len(password.strip()) >= 6:
            hashed_pw = get_password_hash(password.strip())
            initial_status = "ACTIVE"
            email_verified = True
            first_login = False
        else:
            temp_secret = secrets.token_urlsafe(16)
            hashed_pw = get_password_hash(temp_secret)
            initial_status = "INVITED"
            email_verified = False
            first_login = True

        new_user = User(
            id=uuid.uuid4().hex,
            email=official_email,
            official_email=official_email,
            hashed_password=hashed_pw,
            first_name=first_name,
            last_name=last_name,
            full_name=full_name,
            mobile_number=mobile_number,
            department=department,
            designation=designation,
            role=role,
            status=initial_status,
            email_verified=email_verified,
            first_login=first_login,
            created_at=datetime.now(timezone.utc)
        )
        saved_user = await self.user_repo.create(new_user)

        # If invited (no direct password), generate OTP and send activation email
        if initial_status == "INVITED":
            try:
                otp = await self.otp_service.generate_and_store_otp(db, official_email)
                self.email_service.send_activation_otp_email(official_email, otp)
            except Exception as e:
                print(f"[AuthService Warning] Activation email/OTP error for {official_email}: {e}")

        return saved_user

    async def admin_reset_password(self, user_id: str, new_password: str) -> User:
        """Forces password reset for any employee/faculty account (ADMIN only)."""
        user = await self.user_repo.get_by_id(user_id)
        if not user:
            raise NotFoundError(detail="User account not found")

        hashed_pw = get_password_hash(new_password.strip())
        updated = await self.user_repo.update(
            user_id,
            hashed_password=hashed_pw,
            status="ACTIVE",
            first_login=False,
            updated_at=datetime.now(timezone.utc)
        )
        return updated

    async def admin_update_status(self, user_id: str, new_status: str) -> User:
        """Updates employee account lifecycle status (ADMIN only)."""
        valid_statuses = ["ACTIVE", "DISABLED", "LOCKED", "INVITED"]
        status_clean = new_status.upper().strip()
        if status_clean not in valid_statuses:
            raise BadRequestError(detail=f"Invalid status. Must be one of: {valid_statuses}")

        user = await self.user_repo.get_by_id(user_id)
        if not user:
            raise NotFoundError(detail="User account not found")

        updated = await self.user_repo.update(
            user_id,
            status=status_clean,
            updated_at=datetime.now(timezone.utc)
        )
        return updated

    async def register_user(
        self, email: str, password: str, first_name: Optional[str], last_name: Optional[str], role: str
    ) -> User:
        """Standard registration legacy wrapper (Restricted to non-students)."""
        role = role.upper().strip()
        if role == "STUDENT":
            raise AuthError(detail="Student accounts are not supported on this platform.")

        email = email.lower().strip()
        if not email or not password:
            raise BadRequestError(detail="Email and password cannot be empty")

        existing_user = await self.user_repo.get_by_email(email)
        if existing_user:
            raise BadRequestError(detail="Email is already registered")

        hashed_pw = get_password_hash(password)
        new_user = User(
            id=uuid.uuid4().hex,
            email=email,
            official_email=email,
            hashed_password=hashed_pw,
            first_name=first_name,
            last_name=last_name,
            full_name=f"{first_name or ''} {last_name or ''}".strip(),
            role=role,
            status="ACTIVE",
            email_verified=True,
            first_login=False
        )
        return await self.user_repo.create(new_user)

    async def authenticate_user(self, email: str, password: str) -> User:
        """Validates login credentials, checks account activation status, and rejects student role accounts."""
        email = email.lower().strip()
        user = await self.user_repo.get_by_email(email)
        if not user:
            raise AuthError(detail="Invalid credentials")

        if user.role.upper() == "STUDENT":
            raise PermissionDeniedError(detail="Students are not authorized to access this institutional faculty platform.")


        if user.status == "DISABLED":
            raise AuthError(detail="Account disabled. Contact your administrator")

        if user.status == "LOCKED":
            raise AuthError(detail="Account locked. Contact your administrator")

        if user.status == "INVITED" or user.first_login or not user.email_verified:
            raise AuthError(detail="Account not activated. Please complete first-login OTP verification.")

        if not verify_password(password, user.hashed_password):
            raise AuthError(detail="Invalid credentials")

        # Update last login timestamp
        user.last_login = datetime.now(timezone.utc)
        await self.user_repo.update(user)
        return user

    async def request_activation_otp(self, db: AsyncSession, official_email: str) -> str:
        """Resends activation OTP to faculty official email (enforces 60s cooldown)."""
        official_email = official_email.lower().strip()
        user = await self.user_repo.get_by_email(official_email)
        if not user:
            raise NotFoundError(detail="No account found with this official email")

        if user.status == "ACTIVE" and user.email_verified and not user.first_login:
            raise BadRequestError(detail="Account is already activated. Please login using your password.")

        otp = await self.otp_service.generate_and_store_otp(db, official_email)
        self.email_service.send_activation_otp_email(official_email, otp)
        return otp

    async def verify_activation_otp(self, db: AsyncSession, official_email: str, otp: str) -> bool:
        """Validates 6-digit OTP for account activation."""
        official_email = official_email.lower().strip()
        user = await self.user_repo.get_by_email(official_email)
        if not user:
            raise NotFoundError(detail="No account found with this official email")

        return await self.otp_service.verify_otp(db, official_email, otp)

    async def activate_account_and_set_password(
        self, db: AsyncSession, official_email: str, otp: str, new_password: str
    ) -> User:
        """Verifies OTP, sets faculty password, marks email_verified=true, first_login=false, status=ACTIVE."""
        official_email = official_email.lower().strip()
        if len(new_password) < 6:
            raise BadRequestError(detail="Password must be at least 6 characters long")

        user = await self.user_repo.get_by_email(official_email)
        if not user:
            raise NotFoundError(detail="No account found with this official email")

        # Verify OTP
        await self.otp_service.verify_otp(db, official_email, otp)

        # Update credentials and activate account
        user.hashed_password = get_password_hash(new_password)
        user.status = "ACTIVE"
        user.email_verified = True
        user.first_login = False
        user.updated_at = datetime.now(timezone.utc)
        user.last_login = datetime.now(timezone.utc)

        return await self.user_repo.update(user)

    async def get_user_by_id(self, user_id: str) -> User:
        user = await self.user_repo.get_by_id(user_id)
        if not user:
            raise NotFoundError(detail="User not found")
        return user

    async def list_users(self, skip: int = 0, limit: int = 100) -> List[User]:
        return await self.user_repo.list_all(skip=skip, limit=limit)

    async def update_user(
        self, user_id: str, email: str, first_name: Optional[str], last_name: Optional[str], role: str
    ) -> User:
        user = await self.user_repo.get_by_id(user_id)
        if not user:
            raise NotFoundError(detail="User not found")

        email = email.lower().strip()
        if email != user.email:
            existing = await self.user_repo.get_by_email(email)
            if existing:
                raise BadRequestError(detail="Email is already taken by another account")

        user.email = email
        user.first_name = first_name
        user.last_name = last_name
        user.role = role.upper()

        return await self.user_repo.update(user)

    async def delete_user(self, user_id: str) -> bool:
        user = await self.user_repo.get_by_id(user_id)
        if not user:
            raise NotFoundError(detail="User not found")
        return await self.user_repo.delete(user_id)

    async def change_password(self, user_id: str, old_password: str, new_password: str) -> None:
        user = await self.user_repo.get_by_id(user_id)
        if not user:
            raise NotFoundError(detail="User not found")

        if not verify_password(old_password, user.hashed_password):
            raise AuthError(detail="Incorrect old password")

        if len(new_password) < 6:
            raise BadRequestError(detail="Password must be at least 6 characters long")

        user.hashed_password = get_password_hash(new_password)
        await self.user_repo.update(user)

    async def logout_user(self, token: str, token_repo: IBlacklistedTokenRepository) -> None:
        await token_repo.blacklist_token(token)


    async def refresh_access_token(self, refresh_token: str, token_repo: IBlacklistedTokenRepository) -> str:
        if await token_repo.is_token_blacklisted(refresh_token):
            raise AuthError(detail="Refresh token has been revoked")


        payload = decode_token(refresh_token)
        if not payload or payload.get("type") != "refresh":
            raise AuthError(detail="Invalid refresh token")

        user_id = payload.get("sub")
        if not user_id:
            raise AuthError(detail="Invalid token payload")

        user = await self.user_repo.get_by_id(user_id)
        if not user:
            raise NotFoundError(detail="User not found")

        return create_access_token(subject=user.id)
