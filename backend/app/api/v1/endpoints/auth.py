from fastapi import APIRouter, Depends, status
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.schemas.auth import (
    UserRegister, UserResponse, Token, UserUpdate, ChangePassword, RefreshTokenRequest,
    AdminCreateUserRequest, SendOTPRequest, VerifyOTPRequest, SetPasswordRequest
)
from app.api.dependencies import (
    get_auth_service, get_current_user, get_current_admin, get_token_repository
)
from app.infrastructure.db.connection import get_db
from app.services.auth import AuthService
from app.infrastructure.repositories.token_repository import BlacklistedTokenRepository
from app.core.security import create_access_token, create_refresh_token
from app.domain.models.models import User

router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")

@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(
    user_in: UserRegister,
    current_admin: User = Depends(get_current_admin),
    auth_service: AuthService = Depends(get_auth_service)
):
    """Registers an authorized staff account (Restricted strictly to system Administrators)."""
    return await auth_service.register_user(
        email=user_in.email,
        password=user_in.password,
        first_name=user_in.first_name,
        last_name=user_in.last_name,
        role=user_in.role
    )


# --- ADMINISTRATOR PROVISIONING ENDPOINT ---


@router.post("/admin/create-account", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def admin_create_account(
    req: AdminCreateUserRequest,
    current_admin: User = Depends(get_current_admin),
    auth_service: AuthService = Depends(get_auth_service),
    db: AsyncSession = Depends(get_db)
):
    """
    Administrator workflow for provisioning new faculty/employee accounts.
    If direct password is provided, account is set ACTIVE immediately and ready to login.
    """
    return await auth_service.admin_create_account(
        db=db,
        official_email=req.official_email,
        full_name=req.full_name,
        password=req.password,
        mobile_number=req.mobile_number,
        department=req.department,
        designation=req.designation,
        role=req.role
    )

@router.get("/admin/employees", response_model=List[UserResponse])
async def list_all_employees(
    current_admin: User = Depends(get_current_admin),
    auth_service: AuthService = Depends(get_auth_service)
):
    """Lists all employee/faculty accounts under administrative supervision (ADMIN only)."""
    return await auth_service.list_users(skip=0, limit=200)

@router.put("/admin/employees/reset-password", response_model=UserResponse)
async def admin_reset_employee_password(
    req: AdminResetPasswordRequest,
    current_admin: User = Depends(get_current_admin),
    auth_service: AuthService = Depends(get_auth_service)
):
    """Admin overrides and resets password for any employee account (ADMIN only)."""
    return await auth_service.admin_reset_password(user_id=req.user_id, new_password=req.new_password)

@router.put("/admin/employees/status", response_model=UserResponse)
async def admin_update_employee_status(
    req: AdminUpdateStatusRequest,
    current_admin: User = Depends(get_current_admin),
    auth_service: AuthService = Depends(get_auth_service)
):
    """Admin updates employee account status: ACTIVE, DISABLED, or LOCKED (ADMIN only)."""
    return await auth_service.admin_update_status(user_id=req.user_id, new_status=req.status)

# --- FIRST LOGIN ACTIVATION & EMAIL OTP ENDPOINTS ---

@router.post("/activate/send-otp", status_code=status.HTTP_200_OK)
async def send_activation_otp(
    req: SendOTPRequest,
    auth_service: AuthService = Depends(get_auth_service),
    db: AsyncSession = Depends(get_db)
):
    """Resends activation OTP to official email (enforces 60-second cooldown)."""
    otp = await auth_service.request_activation_otp(db=db, official_email=req.official_email)
    return {
        "detail": f"Activation OTP sent to {req.official_email}. Expires in 5 minutes.",
        "otp_sent": True
    }

@router.post("/activate/verify-otp", status_code=status.HTTP_200_OK)
async def verify_activation_otp(
    req: VerifyOTPRequest,
    auth_service: AuthService = Depends(get_auth_service),
    db: AsyncSession = Depends(get_db)
):
    """Validates 6-digit activation OTP without activating account yet."""
    await auth_service.verify_activation_otp(db=db, official_email=req.official_email, otp=req.otp)
    return {
        "detail": "OTP verified successfully. Please set your account password.",
        "verified": True
    }

@router.post("/activate/set-password", response_model=Token, status_code=status.HTTP_200_OK)
async def set_initial_password_and_activate(
    req: SetPasswordRequest,
    auth_service: AuthService = Depends(get_auth_service),
    db: AsyncSession = Depends(get_db)
):
    """
    First Login Activation Completion:
    Validates OTP, sets account password, marks status=ACTIVE, email_verified=True, first_login=False, and returns access JWT.
    """
    user = await auth_service.activate_account_and_set_password(
        db=db,
        official_email=req.official_email,
        otp=req.otp,
        new_password=req.new_password
    )
    access_token = create_access_token(subject=user.id)
    refresh_token = create_refresh_token(subject=user.id)
    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }

# --- STANDARD LOGIN & AUTHENTICATION ENDPOINTS ---

@router.post("/login", response_model=Token)
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    auth_service: AuthService = Depends(get_auth_service)
):
    """Authenticates credentials; returns signed Access and Refresh JWT sessions."""
    user = await auth_service.authenticate_user(email=form_data.username, password=form_data.password)
    access_token = create_access_token(subject=user.id)
    refresh_token = create_refresh_token(subject=user.id)
    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }

@router.post("/logout", status_code=status.HTTP_200_OK)
async def logout(
    token: str = Depends(oauth2_scheme),
    auth_service: AuthService = Depends(get_auth_service),
    token_repo: BlacklistedTokenRepository = Depends(get_token_repository)
):
    """Logs out user session by blacklisting the active Access Token."""
    await auth_service.logout_user(token, token_repo)
    return {"detail": "Successfully logged out"}

@router.get("/me", response_model=UserResponse)
async def get_me(current_user: User = Depends(get_current_user)):
    """Fetches details of the currently authenticated user session."""
    return current_user

@router.post("/refresh", response_model=Token)
async def refresh(
    req: RefreshTokenRequest,
    auth_service: AuthService = Depends(get_auth_service),
    token_repo: BlacklistedTokenRepository = Depends(get_token_repository)
):
    """Refreshes and returns a new Access Token using a valid Refresh Token."""
    new_access = await auth_service.refresh_access_token(req.refresh_token, token_repo)
    return {
        "access_token": new_access,
        "refresh_token": req.refresh_token,
        "token_type": "bearer"
    }

@router.put("/change-password", status_code=status.HTTP_200_OK)
async def change_password(
    req: ChangePassword,
    current_user: User = Depends(get_current_user),
    auth_service: AuthService = Depends(get_auth_service)
):
    """Changes password for the active authenticated user account."""
    await auth_service.change_password(
        user_id=current_user.id,
        old_password=req.old_password,
        new_password=req.new_password
    )
    return {"detail": "Password updated successfully"}

# --- USER MANAGEMENT ENDPOINTS ---

@router.get("/users", response_model=List[UserResponse])
async def list_users(
    skip: int = 0,
    limit: int = 100,
    current_admin: User = Depends(get_current_admin),
    auth_service: AuthService = Depends(get_auth_service)
):
    """Lists accounts with administrative controls (ADMIN only)."""
    return await auth_service.list_users(skip=skip, limit=limit)

@router.post("/users", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user_by_admin(
    user_in: UserRegister,
    current_admin: User = Depends(get_current_admin),
    auth_service: AuthService = Depends(get_auth_service)
):
    """Forces creation of a new user account (ADMIN only)."""
    return await auth_service.register_user(
        email=user_in.email,
        password=user_in.password,
        first_name=user_in.first_name,
        last_name=user_in.last_name,
        role=user_in.role
    )

@router.put("/users/{id}", response_model=UserResponse)
async def update_user_by_admin(
    id: str,
    user_in: UserUpdate,
    current_admin: User = Depends(get_current_admin),
    auth_service: AuthService = Depends(get_auth_service)
):
    """Updates detailed metadata variables of a user account (ADMIN only)."""
    return await auth_service.update_user(
        user_id=id,
        email=user_in.email,
        first_name=user_in.first_name,
        last_name=user_in.last_name,
        role=user_in.role
    )

@router.delete("/users/{id}", status_code=status.HTTP_200_OK)
async def delete_user_by_admin(
    id: str,
    current_admin: User = Depends(get_current_admin),
    auth_service: AuthService = Depends(get_auth_service)
):
    """Deletes an account from the system registry (ADMIN only)."""
    await auth_service.delete_user(id)
    return {"detail": "User deleted successfully"}
