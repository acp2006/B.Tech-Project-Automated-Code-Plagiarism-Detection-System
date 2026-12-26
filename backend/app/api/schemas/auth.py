from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field

class UserRegister(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=6, description="Password must be at least 6 characters long")
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    role: str = Field("FACULTY", description="Role: ADMIN, FACULTY, HOD, OFFICIAL")

class AdminCreateUserRequest(BaseModel):
    official_email: EmailStr
    full_name: str = Field(..., min_length=2, description="Faculty / Official Full Name")
    password: Optional[str] = Field(None, min_length=6, description="Direct initial password set by Admin")
    mobile_number: Optional[str] = None
    department: Optional[str] = "Computer Science & Engineering"
    designation: Optional[str] = "Assistant Professor"
    role: str = Field("FACULTY", description="Role: ADMIN, FACULTY, HOD, OFFICIAL")

class AdminResetPasswordRequest(BaseModel):
    user_id: str
    new_password: str = Field(..., min_length=6, description="New password set by Admin")

class AdminUpdateStatusRequest(BaseModel):
    user_id: str
    status: str = Field(..., description="ACTIVE, DISABLED, LOCKED, INVITED")

class SendOTPRequest(BaseModel):
    official_email: EmailStr

class VerifyOTPRequest(BaseModel):
    official_email: EmailStr
    otp: str = Field(..., min_length=6, max_length=6, description="6-digit verification code")

class SetPasswordRequest(BaseModel):
    official_email: EmailStr
    otp: str = Field(..., min_length=6, max_length=6, description="6-digit verification code")
    new_password: str = Field(..., min_length=6, description="Initial account password")

class UserUpdate(BaseModel):
    email: EmailStr
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    role: str = Field("FACULTY", description="Role: ADMIN, FACULTY, HOD, OFFICIAL")

class ChangePassword(BaseModel):
    old_password: str = Field(..., description="Active password credentials")
    new_password: str = Field(..., min_length=6, description="New password (min length: 6)")

class UserResponse(BaseModel):
    id: str
    email: EmailStr
    official_email: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    full_name: Optional[str] = None
    mobile_number: Optional[str] = None
    department: Optional[str] = None
    designation: Optional[str] = None
    role: str
    status: Optional[str] = "ACTIVE"
    email_verified: Optional[bool] = False
    first_login: Optional[bool] = False
    created_at: datetime
    updated_at: Optional[datetime] = None
    last_login: Optional[datetime] = None

    model_config = {
        "from_attributes": True
    }

class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"

class TokenPayload(BaseModel):
    sub: Optional[str] = None

class RefreshTokenRequest(BaseModel):
    refresh_token: str
