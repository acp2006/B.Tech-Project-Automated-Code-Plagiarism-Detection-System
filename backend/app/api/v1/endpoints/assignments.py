import uuid
from datetime import datetime, timezone
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from pydantic import BaseModel
from typing import Optional, List, Dict, Any

from app.api.dependencies import get_current_user, get_current_admin
from app.domain.models.models import User

router = APIRouter()

# Dynamic in-memory assignment storage with soft-deletion and audit metadata (Starts clean)
ASSIGNMENTS_STORE: Dict[str, Dict[str, Any]] = {}

# Global Activity Audit Log Store
FACULTY_ACTIVITY_LOGS: List[Dict[str, Any]] = []

class AssignmentCreate(BaseModel):
    title: str
    course_code: str
    semester: Optional[str] = "Fall 2026"
    subject: Optional[str] = "Computer Science & Engineering"
    due_date: Optional[str] = "2026-12-31"
    language: Optional[str] = "auto"
    max_marks: Optional[int] = 100
    description: Optional[str] = ""

@router.post("")
def create_assignment(body: AssignmentCreate, current_user: Optional[User] = Depends(get_current_user)):
    """Faculty creates a new assignment."""
    user_email = getattr(current_user, "email", "faculty@vit.ac.in") if hasattr(current_user, "email") else "faculty@vit.ac.in"
    asgn_id = f"asgn_{uuid.uuid4().hex[:8]}"
    new_asgn = {
        "id": asgn_id,
        "title": body.title,
        "course_code": body.course_code or "CSE3001",
        "semester": body.semester or "Fall 2026",
        "subject": body.subject or "Computer Science",
        "due_date": body.due_date or "2026-12-31",
        "language": body.language or "python",
        "max_marks": body.max_marks or 100,
        "description": body.description or "",
        "status": "ACTIVE",
        "submissions_count": 0,
        "created_by": user_email,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "is_deleted": False,
        "deleted_at": None,
        "deleted_by": None
    }
    ASSIGNMENTS_STORE[asgn_id] = new_asgn

    # Log activity for Admin Monitoring
    FACULTY_ACTIVITY_LOGS.insert(0, {
        "id": f"act_{uuid.uuid4().hex[:8]}",
        "event_type": "ASSIGNMENT_CREATED",
        "user_email": user_email,
        "description": f"Created new assignment: '{body.title}' ({new_asgn['course_code']})",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "metadata": {"assignment_id": asgn_id, "course_code": new_asgn['course_code']}
    })

    return new_asgn

@router.get("")
def list_active_assignments(current_user: Optional[User] = Depends(get_current_user)):
    """Lists active (non-deleted) assignments for Faculty view."""
    return [
        asgn for asgn in ASSIGNMENTS_STORE.values()
        if not asgn.get("is_deleted", False)
    ]

@router.delete("/{id}")
def delete_assignment_soft(id: str, current_user: Optional[User] = Depends(get_current_user)):
    """
    Faculty deletes an assignment (Soft Delete).
    Marked is_deleted=True so it vanishes from Faculty active view, but remains visible in Admin Deleted Vault.
    """
    if id not in ASSIGNMENTS_STORE:
        raise HTTPException(status_code=404, detail="Assignment not found")

    user_email = getattr(current_user, "email", "faculty@vit.ac.in") if hasattr(current_user, "email") else "faculty@vit.ac.in"
    asgn = ASSIGNMENTS_STORE[id]
    asgn["is_deleted"] = True
    asgn["deleted_at"] = datetime.now(timezone.utc).isoformat()
    asgn["deleted_by"] = user_email

    # Record in Admin Activity Stream
    FACULTY_ACTIVITY_LOGS.insert(0, {
        "id": f"act_{uuid.uuid4().hex[:8]}",
        "event_type": "ASSIGNMENT_DELETED",
        "user_email": user_email,
        "description": f"Deleted assignment: '{asgn.get('title')}' ({asgn.get('course_code')}). Retained in Admin Vault.",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "metadata": {"assignment_id": id, "deleted_by": user_email}
    })

    return {
        "detail": "Assignment deleted from faculty view. Retained in Admin Institutional Archive.",
        "assignment_id": id,
        "is_deleted": True
    }

@router.get("/admin/vault")
def admin_get_deleted_vault(current_admin: User = Depends(get_current_admin)):
    """Admin retrieves all soft-deleted / archived assignments with deletion provenance."""
    deleted_list = [
        asgn for asgn in ASSIGNMENTS_STORE.values()
        if asgn.get("is_deleted", False)
    ]
    return {
        "total_deleted_count": len(deleted_list),
        "deleted_assignments": deleted_list
    }

@router.post("/admin/restore/{id}")
def admin_restore_assignment(id: str, current_admin: User = Depends(get_current_admin)):
    """Admin restores a previously deleted assignment back to faculty active view."""
    if id not in ASSIGNMENTS_STORE:
        raise HTTPException(status_code=404, detail="Assignment not found")

    asgn = ASSIGNMENTS_STORE[id]
    asgn["is_deleted"] = False
    asgn["deleted_at"] = None
    asgn["deleted_by"] = None

    FACULTY_ACTIVITY_LOGS.insert(0, {
        "id": f"act_{uuid.uuid4().hex[:8]}",
        "event_type": "ASSIGNMENT_RESTORED",
        "user_email": current_admin.email,
        "description": f"Admin restored assignment: '{asgn.get('title')}' back to active state.",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "metadata": {"assignment_id": id}
    })

    return {
        "detail": f"Assignment '{asgn.get('title')}' restored successfully.",
        "assignment": asgn
    }
