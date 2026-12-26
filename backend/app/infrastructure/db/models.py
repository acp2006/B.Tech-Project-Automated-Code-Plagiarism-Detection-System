import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, String, Float, Integer, ForeignKey, JSON, DateTime, Table, Text

from sqlalchemy.orm import relationship
from app.infrastructure.db.connection import Base

def generate_uuid() -> str:
    """Generates a unique 36-character hexadecimal UUID string."""
    return uuid.uuid4().hex

# M2M Association Table for Users and Roles
user_roles = Table(
    "user_roles",
    Base.metadata,
    Column("user_id", String(36), ForeignKey("users.id", ondelete="CASCADE"), primary_key=True),
    Column("role_id", String(36), ForeignKey("roles.id", ondelete="CASCADE"), primary_key=True)
)

# M2M Association Table for Roles and Permissions
role_permissions = Table(
    "role_permissions",
    Base.metadata,
    Column("role_id", String(36), ForeignKey("roles.id", ondelete="CASCADE"), primary_key=True),
    Column("permission_id", String(36), ForeignKey("permissions.id", ondelete="CASCADE"), primary_key=True)
)

from sqlalchemy import Column, String, Float, Integer, ForeignKey, JSON, DateTime, Table, Text, Boolean

class UserDB(Base):
    __tablename__ = "users"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    email = Column(String(255), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    first_name = Column(String(100), nullable=True)
    last_name = Column(String(100), nullable=True)
    full_name = Column(String(255), nullable=True)
    official_email = Column(String(255), unique=True, nullable=True, index=True)
    mobile_number = Column(String(50), nullable=True)
    department = Column(String(100), nullable=True)
    designation = Column(String(100), nullable=True)
    role = Column(String(20), default="FACULTY", nullable=False, index=True)  # ADMIN, FACULTY, HOD, OFFICIAL
    status = Column(String(30), default="INVITED", nullable=False, index=True)  # INVITED, ACTIVE, DISABLED, LOCKED
    email_verified = Column(Boolean, default=False, nullable=False)
    first_login = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))
    last_login = Column(DateTime, nullable=True)

    submissions = relationship("SubmissionDB", back_populates="user", cascade="all, delete-orphan")
    roles = relationship("RoleDB", secondary=user_roles, back_populates="users", lazy="selectin")


class OTPRecordDB(Base):
    __tablename__ = "otp_records"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    email = Column(String(255), nullable=False, index=True)
    otp_hash = Column(String(255), nullable=False)
    attempts = Column(Integer, default=0, nullable=False)
    expires_at = Column(DateTime, nullable=False, index=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    invalidated = Column(Boolean, default=False, nullable=False)



class RoleDB(Base):
    __tablename__ = "roles"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    name = Column(String(50), unique=True, nullable=False, index=True)  # ADMINISTRATOR, FACULTY, STUDENT
    description = Column(String(255), nullable=True)

    users = relationship("UserDB", secondary=user_roles, back_populates="roles")
    permissions = relationship("PermissionDB", secondary=role_permissions, back_populates="roles", lazy="selectin")


class PermissionDB(Base):
    __tablename__ = "permissions"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    name = Column(String(50), unique=True, nullable=False, index=True)  # manage_users, upload_assignments, etc.
    description = Column(String(255), nullable=True)

    roles = relationship("RoleDB", secondary=role_permissions, back_populates="permissions")


class BlacklistedTokenDB(Base):
    __tablename__ = "blacklisted_tokens"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    token = Column(String(512), unique=True, nullable=False, index=True)
    blacklisted_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)


class SubmissionDB(Base):
    __tablename__ = "submissions"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    filename = Column(String(255), nullable=False)
    file_path = Column(String(512), nullable=False)
    language = Column(String(50), nullable=False)
    ast_json = Column(JSON, nullable=True)
    status = Column(String(20), default="PENDING", nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)

    user = relationship("UserDB", back_populates="submissions")
    defects = relationship("DefectDB", back_populates="submission", cascade="all, delete-orphan")
    ai_explanation = relationship("AIExplanationDB", back_populates="submission", uselist=False, cascade="all, delete-orphan")


class SimilarityResultDB(Base):
    __tablename__ = "similarity_results"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    submission_a_id = Column(String(36), ForeignKey("submissions.id", ondelete="CASCADE"), nullable=False)
    submission_b_id = Column(String(36), ForeignKey("submissions.id", ondelete="CASCADE"), nullable=False)
    tokens_similarity = Column(Float, nullable=False)
    ast_similarity = Column(Float, nullable=False)
    total_similarity = Column(Float, nullable=False)
    match_locations = Column(JSON, nullable=True)


class DefectDB(Base):
    __tablename__ = "defects"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    submission_id = Column(String(36), ForeignKey("submissions.id", ondelete="CASCADE"), nullable=False)
    rule_id = Column(String(100), nullable=False)
    category = Column(String(50), nullable=False)
    severity = Column(String(20), nullable=False)
    line_number = Column(Integer, nullable=False)
    description = Column(String(500), nullable=False)
    code_snippet = Column(String(1000), nullable=False)

    submission = relationship("SubmissionDB", back_populates="defects")


class AIExplanationDB(Base):
    __tablename__ = "ai_explanations"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    submission_id = Column(String(36), ForeignKey("submissions.id", ondelete="CASCADE"), nullable=False, unique=True)
    summary = Column(String(2000), nullable=False)
    design_smells = Column(JSON, nullable=True)
    refactoring_tips = Column(JSON, nullable=True)
    generated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)

    submission = relationship("SubmissionDB", back_populates="ai_explanation")


class FileDB(Base):
    __tablename__ = "files"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    submission_id = Column(String(36), ForeignKey("submissions.id", ondelete="CASCADE"), nullable=False)
    filename = Column(String(255), nullable=False)
    relative_path = Column(String(512), nullable=False)
    file_path = Column(String(512), nullable=False)
    extension = Column(String(20), nullable=False)
    language = Column(String(50), nullable=False)
    file_size_bytes = Column(Integer, nullable=False, default=0)

    ast_data = relationship("ASTDataDB", back_populates="file", uselist=False, cascade="all, delete-orphan")
    metrics = relationship("StructuralMetricsDB", back_populates="file", uselist=False, cascade="all, delete-orphan")


class ASTDataDB(Base):
    __tablename__ = "ast_data"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    file_id = Column(String(36), ForeignKey("files.id", ondelete="CASCADE"), nullable=False, unique=True)
    raw_ast = Column(JSON, nullable=True)
    normalized_ast = Column(JSON, nullable=True)
    total_nodes = Column(Integer, nullable=False, default=0)

    file = relationship("FileDB", back_populates="ast_data")


class StructuralMetricsDB(Base):
    __tablename__ = "structural_metrics"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    file_id = Column(String(36), ForeignKey("files.id", ondelete="CASCADE"), nullable=False, unique=True)
    lines_of_code = Column(Integer, nullable=False, default=0)
    number_of_functions = Column(Integer, nullable=False, default=0)
    number_of_classes = Column(Integer, nullable=False, default=0)
    max_depth = Column(Integer, nullable=False, default=0)
    number_of_loops = Column(Integer, nullable=False, default=0)
    number_of_conditions = Column(Integer, nullable=False, default=0)
    number_of_returns = Column(Integer, nullable=False, default=0)
    cyclomatic_complexity = Column(Integer, nullable=False, default=1)
    comment_ratio = Column(Float, nullable=False, default=0.0)
    avg_function_size = Column(Float, nullable=False, default=0.0)

    file = relationship("FileDB", back_populates="metrics")


class StructuralComparisonDB(Base):
    __tablename__ = "structural_comparisons"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    submission_a_id = Column(String(36), ForeignKey("submissions.id", ondelete="CASCADE"), nullable=False)
    submission_b_id = Column(String(36), ForeignKey("submissions.id", ondelete="CASCADE"), nullable=False)
    similarity_score = Column(Float, nullable=False)
    node_structure_score = Column(Float, nullable=False)
    function_match_score = Column(Float, nullable=False)
    control_flow_score = Column(Float, nullable=False)
    call_graph_score = Column(Float, nullable=False)
    complexity_score = Column(Float, nullable=False)
    confidence_level = Column(String(20), nullable=False)  # VERY_HIGH, HIGH, MEDIUM, LOW
    matched_components = Column(JSON, nullable=True)
    explanation_data = Column(JSON, nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)


class QualityAuditDB(Base):
    __tablename__ = "quality_audits"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    file_id = Column(String(36), ForeignKey("files.id", ondelete="CASCADE"), nullable=False, unique=True)
    maintainability_index = Column(Float, nullable=False)
    quality_grade = Column(String(20), nullable=False)  # EXCELLENT, GOOD, MODERATE, POOR
    cognitive_complexity = Column(Integer, nullable=False, default=0)
    defect_count = Column(Integer, nullable=False, default=0)
    defect_items = Column(JSON, nullable=True)
    quality_metrics = Column(JSON, nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)


class FeatureProfileDB(Base):
    __tablename__ = "feature_profiles"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    submission_id = Column(String(36), ForeignKey("submissions.id", ondelete="CASCADE"), nullable=False, unique=True)
    language = Column(String(50), nullable=False)
    metrics_json = Column(JSON, nullable=False)
    quality_json = Column(JSON, nullable=False)
    complexity_json = Column(JSON, nullable=False)
    performance_json = Column(JSON, nullable=False)
    feature_vector = Column(JSON, nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)


class HISEComparisonDB(Base):
    __tablename__ = "hise_comparisons"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    submission_a_id = Column(String(36), ForeignKey("submissions.id", ondelete="CASCADE"), nullable=False)
    submission_b_id = Column(String(36), ForeignKey("submissions.id", ondelete="CASCADE"), nullable=False)
    ast_score = Column(Float, nullable=False)
    feature_score = Column(Float, nullable=False)
    control_score = Column(Float, nullable=False)
    graph_score = Column(Float, nullable=False)
    complexity_score = Column(Float, nullable=False)
    ai_score = Column(Float, nullable=False, default=0.0)
    final_score = Column(Float, nullable=False)
    confidence = Column(String(20), nullable=False)  # VERY_HIGH, HIGH, MEDIUM, LOW
    risk_level = Column(String(20), nullable=False)  # CRITICAL, HIGH, MODERATE, LOW
    evidence_json = Column(JSON, nullable=True)
    status = Column(String(20), default="COMPLETED", nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)


class AssignmentDB(Base):
    __tablename__ = "assignments"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    title = Column(String(255), nullable=False)
    course_code = Column(String(50), nullable=False)
    semester = Column(String(50), nullable=False)
    subject = Column(String(100), nullable=False)
    due_date = Column(String(50), nullable=True)
    language = Column(String(50), nullable=False)
    max_marks = Column(Integer, default=100, nullable=False)
    description = Column(Text, nullable=True)
    created_by = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    is_deleted = Column(Boolean, default=False, nullable=False)
    deleted_at = Column(DateTime, nullable=True)
    deleted_by = Column(String(36), nullable=True)


class AuditLogDB(Base):
    __tablename__ = "audit_logs"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    event_type = Column(String(100), nullable=False)
    user_id = Column(String(36), nullable=True)
    user_email = Column(String(255), nullable=True)
    description = Column(Text, nullable=False)
    metadata_json = Column(JSON, nullable=True)
    timestamp = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)


class InstitutionalMessageDB(Base):
    __tablename__ = "institutional_messages"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    sender_id = Column(String(36), nullable=False)
    sender_name = Column(String(255), nullable=False)
    sender_role = Column(String(50), nullable=False)
    recipient_id = Column(String(36), nullable=True)  # Nullable for broadcast
    recipient_name = Column(String(255), nullable=True)
    content = Column(Text, nullable=False)
    category = Column(String(50), default="DIRECT", nullable=False)  # DIRECT, DISPUTE, DIRECTIVE, ANNOUNCEMENT
    is_read = Column(Boolean, default=False, nullable=False)
    timestamp = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)







