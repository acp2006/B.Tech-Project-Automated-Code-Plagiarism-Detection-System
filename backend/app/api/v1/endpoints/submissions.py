import os
import uuid
import shutil
from typing import List
from fastapi import APIRouter, Depends, UploadFile, File, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.core.exceptions import BadRequestError, NotFoundError, PermissionDeniedError
from app.infrastructure.db.connection import get_db
from app.infrastructure.repositories.submission_repository import SubmissionRepository
from app.services.upload import UploadService
from app.domain.models.models import Submission, User
from app.api.dependencies import get_current_user
from app.api.schemas.submission import SubmissionResponse

router = APIRouter()

@router.post("/upload", response_model=List[SubmissionResponse], status_code=status.HTTP_201_CREATED)
async def upload_assignment(
    file: UploadFile = File(...),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Saves and processes uploaded files (ZIP archives, single source code files, or document sheets)."""
    filename = file.filename or "file.txt"
    ext = os.path.splitext(filename)[1].lower()

    sub_id = uuid.uuid4().hex
    user_upload_dir = os.path.join(settings.UPLOAD_DIR, current_user.id)
    os.makedirs(user_upload_dir, exist_ok=True)
    
    # Store locally as temporary file to inspect
    temp_path = os.path.join(user_upload_dir, f"temp_{sub_id}_{filename}")
    try:
        with open(temp_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
    except Exception as e:
        raise BadRequestError(detail=f"Unable to write upload payload: {str(e)}")

    upload_service = UploadService(db)

    try:
        if ext == ".zip":
            # Decompress and parse contents recursively
            subs = await upload_service.process_uploaded_archive(temp_path, current_user)
            # Remove temp archive file
            if os.path.exists(temp_path):
                os.remove(temp_path)
            return subs
        else:
            # Shift temp file to permanent local sandbox
            dest_path = os.path.join(user_upload_dir, f"{sub_id}_{filename}")
            shutil.move(temp_path, dest_path)
            
            sub = await upload_service.process_single_file(sub_id, filename, dest_path, current_user)
            if not sub:
                # Cleanup if classification returned None (e.g. unknown format)
                if os.path.exists(dest_path):
                    os.remove(dest_path)
                raise BadRequestError(detail=f"Unsupported file format: {ext}")
            return [sub]
    except Exception as e:
        # Cleanup temp remnants on failure
        if os.path.exists(temp_path):
            os.remove(temp_path)
        raise e

@router.get("/", response_model=List[SubmissionResponse])
async def list_submissions(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Lists submissions: students only see their own; faculty/admin can view entire repository."""
    repo = SubmissionRepository(db)
    user_id_filter = current_user.id if current_user.role == "STUDENT" else None
    return await repo.list_all(user_id=user_id_filter)

@router.delete("/clear/all", status_code=status.HTTP_200_OK)
async def clear_all_submissions(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Clears all uploaded submissions for the current user or system."""
    repo = SubmissionRepository(db)
    user_id_filter = current_user.id if current_user.role == "STUDENT" else None
    count = await repo.delete_all(user_id=user_id_filter)
    return {"message": f"Successfully cleared {count} submissions.", "cleared_count": count}

@router.delete("/{id}", status_code=status.HTTP_200_OK)
async def delete_submission(
    id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Deletes a specific submission by ID."""
    repo = SubmissionRepository(db)
    sub = await repo.get_by_id(id)
    if not sub:
        raise NotFoundError(detail="Submission not found")
    if current_user.role == "STUDENT" and sub.user_id != current_user.id:
        raise PermissionDeniedError(detail="Access denied")
    
    # Remove file from disk
    if sub.file_path and os.path.exists(sub.file_path):
        try:
            os.remove(sub.file_path)
        except Exception:
            pass
            
    await repo.delete(id)
    return {"message": "Submission deleted successfully", "id": id}

@router.get("/{id}/content")

async def get_submission_content(
    id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Retrieves source code text content of a submission."""
    repo = SubmissionRepository(db)
    sub = await repo.get_by_id(id)
    if not sub:
        raise NotFoundError(detail="Submission not found")
    
    code = ""
    if sub.file_path and os.path.exists(sub.file_path):
        try:
            with open(sub.file_path, "r", encoding="utf-8", errors="ignore") as f:
                code = f.read()
        except Exception:
            code = "// Error reading file from disk"
    return {"id": sub.id, "filename": sub.filename, "content": code}


