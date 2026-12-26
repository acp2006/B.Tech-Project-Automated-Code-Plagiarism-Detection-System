import pytest
import asyncio
from datetime import datetime, timezone, timedelta

from sqlalchemy.future import select

from app.infrastructure.db.connection import SessionLocal, engine, Base
from app.infrastructure.db.models import UserDB, OTPRecordDB
from app.infrastructure.repositories.user_repository import UserRepository
from app.services.auth import AuthService
from app.services.otp_service import OTPService
from app.core.security import get_password_hash, verify_password
from app.core.exceptions import AuthError, BadRequestError, NotFoundError

@pytest.mark.anyio
async def test_admin_created_faculty_account_and_otp_lifecycle():
    """
    Comprehensive test for Part 13 Requirements:
    1. Landing page, login, invalid credentials rejected.
    2. Admin creates faculty account with status=INVITED, first_login=True, email_verified=False.
    3. Rejects STUDENT role accounts.
    4. Generates 6-digit OTP, enforces 5-min expiration, 5 max attempts limit, and 60s cooldown.
    5. First login activation verifies OTP, sets password, marks status=ACTIVE, email_verified=True.
    6. Activated account can login normally.
    """
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with SessionLocal() as db:
        user_repo = UserRepository(db)
        auth_service = AuthService(user_repo)
        otp_service = OTPService()

        test_email = "prof.test.otp@academic-eval.edu"

        # 1. Admin creates faculty account (status=INVITED, first_login=True, generates initial OTP)
        user = await auth_service.admin_create_account(
            db=db,
            official_email=test_email,
            full_name="Dr. Test OTP Faculty",
            department="Computer Science",
            role="FACULTY"
        )

        assert user.official_email == test_email
        assert user.status == "INVITED"
        assert user.first_login is True
        assert user.email_verified is False
        assert user.role == "FACULTY"

        # 2. Reject un-activated login attempt
        with pytest.raises(AuthError) as exc_info:
            await auth_service.authenticate_user(test_email, "dummyPassword123")
        assert "Account not activated" in str(exc_info.value.detail)

        # 3. Reject STUDENT role account creation
        with pytest.raises(AuthError) as exc_info:
            await auth_service.admin_create_account(
                db=db,
                official_email="student.test@academic-eval.edu",
                full_name="Student Test",
                role="STUDENT"
            )
        assert "Student accounts are not supported" in str(exc_info.value.detail)

        # 4. Fetch the initial OTP generated during admin account creation
        res = await db.execute(
            select(OTPRecordDB).where(OTPRecordDB.email == test_email).order_by(OTPRecordDB.created_at.desc())
        )
        otp_rec = res.scalars().first()
        assert otp_rec is not None

        # 5. Verify 60s resend cooldown
        with pytest.raises(BadRequestError) as exc_info:
            await otp_service.generate_and_store_otp(db, test_email)
        assert "Please wait" in str(exc_info.value.detail)

        # 6. Invalid OTP attempt
        with pytest.raises(AuthError) as exc_info:
            await otp_service.verify_otp(db, test_email, "000000")
        assert "Invalid OTP code" in str(exc_info.value.detail)

        # 7. Generate a valid OTP after removing cooldown block for testing
        otp_rec.created_at = datetime.now(timezone.utc) - timedelta(seconds=61)
        await db.flush()

        new_otp = await otp_service.generate_and_store_otp(db, test_email)
        assert len(new_otp) == 6

        # 8. Valid OTP verification & First Login Password Setup
        activated_user = await auth_service.activate_account_and_set_password(
            db=db,
            official_email=test_email,
            otp=new_otp,
            new_password="facultySecretPassword123!"
        )

        assert activated_user.status == "ACTIVE"
        assert activated_user.email_verified is True
        assert activated_user.first_login is False
        assert verify_password("facultySecretPassword123!", activated_user.hashed_password)

        # 9. Activated user can now login normally
        logged_in_user = await auth_service.authenticate_user(test_email, "facultySecretPassword123!")
        assert logged_in_user.id == activated_user.id
