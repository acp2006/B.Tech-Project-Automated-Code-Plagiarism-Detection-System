import uuid
from datetime import datetime, timezone
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import Optional, List, Dict, Any

from app.api.dependencies import get_current_user, get_current_admin
from app.domain.models.models import User
from app.api.v1.endpoints.assignments import FACULTY_ACTIVITY_LOGS

router = APIRouter()

# In-memory Institutional Message Store
INSTITUTIONAL_MESSAGES: List[Dict[str, Any]] = [
    {
        "id": "msg_1",
        "sender_id": "admin_root",
        "sender_name": "System Administrator",
        "sender_role": "ADMIN",
        "recipient_id": "faculty@vit.ac.in",
        "recipient_name": "Faculty Evaluation Committee",
        "content": "Welcome to the Fall 2026 Code Integrity Portal. Please ensure all Lab Assessment 2 submissions are uploaded before the November 15 deadline.",
        "category": "DIRECTIVE",
        "is_read": True,
        "timestamp": datetime.now(timezone.utc).isoformat()
    },
    {
        "id": "msg_2",
        "sender_id": "faculty_user",
        "sender_name": "Dr. Avaneesh Pawar",
        "sender_role": "FACULTY",
        "recipient_id": "admin_root",
        "recipient_name": "System Administrator",
        "content": "Requesting verification for 3 high-risk similarity matches detected in CSE3001 DAA Assignment 4.",
        "category": "DISPUTE",
        "is_read": False,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }
]

class SendMessageRequest(BaseModel):
    recipient_id: Optional[str] = None
    recipient_name: Optional[str] = "System Administrator"
    content: str
    category: Optional[str] = "DIRECT"  # DIRECT, DISPUTE, DIRECTIVE, ANNOUNCEMENT

@router.get("/messages")
def get_messages(current_user: User = Depends(get_current_user)):
    """
    Retrieves message history for the active user.
    Admins can see all messages; Faculty see messages where they are sender or recipient.
    """
    if current_user.role == "ADMIN":
        return INSTITUTIONAL_MESSAGES
    
    return [
        m for m in INSTITUTIONAL_MESSAGES
        if m.get("sender_id") == current_user.id or 
           m.get("recipient_id") == current_user.email or 
           m.get("recipient_id") == "all_faculty" or
           m.get("sender_role") == "ADMIN"
    ]

@router.post("/send")
def send_message(body: SendMessageRequest, current_user: User = Depends(get_current_user)):
    """Sends a direct message between Admin and Faculty."""
    if not body.content.strip():
        raise HTTPException(status_code=400, detail="Message content cannot be empty")

    new_msg = {
        "id": f"msg_{uuid.uuid4().hex[:8]}",
        "sender_id": current_user.id,
        "sender_name": current_user.full_name or current_user.email,
        "sender_role": current_user.role,
        "recipient_id": body.recipient_id or "admin_root",
        "recipient_name": body.recipient_name,
        "content": body.content.strip(),
        "category": body.category,
        "is_read": False,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

    INSTITUTIONAL_MESSAGES.insert(0, new_msg)

    # Log to Admin Activity Log
    FACULTY_ACTIVITY_LOGS.insert(0, {
        "id": f"act_{uuid.uuid4().hex[:8]}",
        "event_type": "MESSAGE_SENT",
        "user_email": current_user.email,
        "description": f"{current_user.role} {current_user.full_name or current_user.email} sent message to {body.recipient_name}: '{body.content[:40]}...'",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "metadata": {"category": body.category}
    })

    return new_msg

@router.get("/activity-feed")
def get_admin_activity_feed(current_admin: User = Depends(get_current_admin)):
    """Retrieves live real-time faculty update and activity monitoring feed (ADMIN only)."""
    return {
        "total_events_count": len(FACULTY_ACTIVITY_LOGS),
        "events": FACULTY_ACTIVITY_LOGS
    }
