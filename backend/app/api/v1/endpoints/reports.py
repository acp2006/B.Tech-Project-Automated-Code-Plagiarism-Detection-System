from fastapi import APIRouter, Depends, status
from fastapi.responses import Response
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import NotFoundError, PermissionDeniedError
from app.infrastructure.db.connection import get_db
from app.infrastructure.repositories.submission_repository import SubmissionRepository
from app.infrastructure.repositories.similarity_repository import SimilarityRepository
from app.infrastructure.repositories.defect_repository import DefectRepository
from app.infrastructure.repositories.ai_repository import AIExplanationRepository
from app.services.reporting import ReportingService
from app.domain.models.models import User
from app.api.dependencies import get_current_user

router = APIRouter()

@router.get("/pdf/{submission_id}")
async def download_pdf_report(
    submission_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Compiles code defects, similarities, and AI reviews into a formatted, downloadable PDF report."""
    sub_repo = SubmissionRepository(db)
    sim_repo = SimilarityRepository(db)
    defect_repo = DefectRepository(db)
    ai_repo = AIExplanationRepository(db)

    sub = await sub_repo.get_by_id(submission_id)
    if not sub:
        raise NotFoundError(detail="Submission not found")
    if current_user.role == "STUDENT" and sub.user_id != current_user.id:
        raise PermissionDeniedError(detail="Access denied to report data")

    defects = await defect_repo.get_defects_by_submission(sub.id)
    similarity = await sim_repo.get_similarity_for_submission(sub.id)
    ai_explanation = await ai_repo.get_by_submission_id(sub.id)

    reporting_service = ReportingService()
    pdf_bytes = reporting_service.generate_pdf_report(
        submission=sub,
        defects=defects,
        similarity_results=similarity,
        ai_explanation=ai_explanation
    )

    headers = {
        'Content-Disposition': f'attachment; filename="report_{sub.id[:8]}_{sub.filename}.pdf"'
    }
    return Response(content=pdf_bytes, media_type="application/pdf", headers=headers)

@router.get("/excel/batch")
async def download_excel_batch_report(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Exports entire batch repository submission inventories, plagiarism matrices, and defect logs into an Excel spreadsheet."""
    if current_user.role == "STUDENT":
        raise PermissionDeniedError(detail="Only faculty or administrators can download batch excel reports")

    sub_repo = SubmissionRepository(db)
    sim_repo = SimilarityRepository(db)
    defect_repo = DefectRepository(db)

    submissions = await sub_repo.list_all()
    all_sims = []
    all_defects = []

    for sub in submissions:
        sims = await sim_repo.get_similarity_for_submission(sub.id)
        all_sims.extend(sims)
        defects = await defect_repo.get_defects_by_submission(sub.id)
        all_defects.extend(defects)

    # Deduplicate similarity records by ID
    unique_sims = list({s.id: s for s in all_sims}.values())
    unique_defects = list({d.id: d for d in all_defects}.values())

    reporting_service = ReportingService()
    excel_bytes = reporting_service.generate_excel_batch_report(
        submissions=submissions,
        similarity_results=unique_sims,
        all_defects=unique_defects
    )

    headers = {
        'Content-Disposition': 'attachment; filename="batch_code_audit_report.xlsx"'
    }
    return Response(content=excel_bytes, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", headers=headers)

@router.get("/csv/batch")
async def download_csv_batch_report(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Exports batch repository audit summary in CSV format for university LMS integration."""
    if current_user.role == "STUDENT":
        raise PermissionDeniedError(detail="Only faculty or administrators can download batch CSV reports")

    sub_repo = SubmissionRepository(db)
    defect_repo = DefectRepository(db)

    submissions = await sub_repo.list_all()
    all_defects = []
    for sub in submissions:
        defects = await defect_repo.get_defects_by_submission(sub.id)
        all_defects.extend(defects)

    from app.modules.reports.csv_generator import CSVBatchReportGenerator
    csv_gen = CSVBatchReportGenerator()
    sub_dicts = [{"id": s.id, "user_id": s.user_id, "filename": s.filename, "language": s.language, "status": s.status, "created_at": str(s.created_at)} for s in submissions]
    defect_dicts = [{"submission_id": d.submission_id} for d in all_defects]

    csv_out = csv_gen.generate_csv_batch_report(sub_dicts, defect_dicts)
    headers = {
        'Content-Disposition': 'attachment; filename="lms_batch_code_audit.csv"'
    }
    return Response(content=csv_out.getvalue(), media_type="text/csv", headers=headers)


