from datetime import datetime, timezone
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, field

@dataclass
class Permission:
    id: str
    name: str
    description: Optional[str] = None

@dataclass
class Role:
    id: str
    name: str
    description: Optional[str] = None
    permissions: List[Permission] = field(default_factory=list)

@dataclass
class User:
    id: str
    email: str
    hashed_password: str
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    full_name: Optional[str] = None
    official_email: Optional[str] = None
    mobile_number: Optional[str] = None
    department: Optional[str] = None
    designation: Optional[str] = None
    role: str = "FACULTY"
    status: str = "INVITED"
    email_verified: bool = False
    first_login: bool = True
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: Optional[datetime] = None
    last_login: Optional[datetime] = None
    roles: List[Role] = field(default_factory=list)

@dataclass
class OTPRecord:
    id: str
    email: str
    otp_hash: str
    attempts: int = 0
    expires_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    invalidated: bool = False


@dataclass
class BlacklistedToken:
    id: str
    token: str
    blacklisted_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

@dataclass
class Submission:
    id: str
    user_id: str
    filename: str
    file_path: str
    language: str
    ast_json: Optional[Dict[str, Any]] = None
    status: str = "PENDING"  # "PENDING", "COMPLETED", "FAILED"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

@dataclass
class SimilarityResult:
    id: str
    submission_a_id: str
    submission_b_id: str
    tokens_similarity: float
    ast_similarity: float
    total_similarity: float
    match_locations: List[Dict[str, Any]] = field(default_factory=list)

@dataclass
class Defect:
    id: str
    submission_id: str
    rule_id: str
    category: str  # "SMELL", "SECURITY", "BUG"
    severity: str  # "LOW", "MEDIUM", "HIGH"
    line_number: int
    description: str
    code_snippet: str

@dataclass
class AIExplanation:
    id: str
    submission_id: str
    summary: str
    design_smells: List[Dict[str, Any]] = field(default_factory=list)
    refactoring_tips: List[Dict[str, Any]] = field(default_factory=list)
    generated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
