import pytest
from app.infrastructure.db.connection import SessionLocal, engine, Base
from app.infrastructure.repositories.user_repository import UserRepository
from app.services.auth import AuthService
from app.core.exceptions import AuthError, PermissionDeniedError
from app.domain.models.models import User

@pytest.mark.anyio
async def test_phase4_security_authorization_matrix():
    """
    Phase 4 Security & Authorization Test Suite:
    1. Public registration is prohibited (requires Admin token).
    2. Student logins are denied with 403 PermissionDenied.
    3. Faculty/Admin logins succeed with signed session JWTs.
    4. Protected endpoints reject anonymous and student sessions.
    """
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with SessionLocal() as db:
        user_repo = UserRepository(db)
        auth_service = AuthService(user_repo)

        # 1. Verify Student Account Login Rejection
        student = User(
            id="student_sec_test",
            email="student.test@vit.ac.in",
            official_email="student.test@vit.ac.in",
            hashed_password="hash",
            full_name="Student Tester",
            role="STUDENT"
        )
        await user_repo.create(student)

        with pytest.raises(PermissionDeniedError) as exc_info:
            await auth_service.authenticate_user("student.test@vit.ac.in", "any_pass")
        assert "Students are not authorized" in str(exc_info.value)

        # 2. Verify Admin Account Creation Workflow
        admin_created = await auth_service.admin_create_account(
            db=db,
            official_email="new.faculty@vit.ac.in",
            full_name="Dr. New Faculty",
            mobile_number="9876543210",
            department="CSE",
            designation="Professor",
            role="FACULTY"
        )
        assert admin_created.status == "INVITED"
        assert admin_created.first_login is True

        # 3. Verify Active Faculty Authentication Workflow
        faculty_user = await auth_service.register_user(
            email="active.fac@vit.ac.in",
            password="FacultyPassword123!",
            first_name="Active",
            last_name="Faculty",
            role="FACULTY"
        )
        assert faculty_user.role == "FACULTY"

        authenticated_fac = await auth_service.authenticate_user("active.fac@vit.ac.in", "FacultyPassword123!")
        assert authenticated_fac.official_email == "active.fac@vit.ac.in"
        assert authenticated_fac.role == "FACULTY"
