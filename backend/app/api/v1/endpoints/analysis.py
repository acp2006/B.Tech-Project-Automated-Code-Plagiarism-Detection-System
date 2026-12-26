import uuid
from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import NotFoundError, PermissionDeniedError, BadRequestError
from app.infrastructure.db.connection import get_db
from app.infrastructure.repositories.submission_repository import SubmissionRepository
from app.infrastructure.repositories.similarity_repository import SimilarityRepository
from app.infrastructure.repositories.defect_repository import DefectRepository
from app.infrastructure.repositories.ai_repository import AIExplanationRepository
from app.services.similarity import SimilarityService
from app.services.defect import DefectDetectionService
from app.services.ai import AIService
from app.domain.models.models import User, SimilarityResult, Defect, AIExplanation
from app.api.dependencies import get_current_user
from app.api.schemas.submission import AnalysisResultResponse

router = APIRouter()

@router.post("/run/{submission_id}", response_model=AnalysisResultResponse)
async def run_analysis(
    submission_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Executes the AST compiler pipeline: compares against other codebase entries, checks defects, queries AI, and saves results."""
    sub_repo = SubmissionRepository(db)
    sim_repo = SimilarityRepository(db)
    defect_repo = DefectRepository(db)
    ai_repo = AIExplanationRepository(db)

    # Fetch targeted submission
    sub = await sub_repo.get_by_id(submission_id)
    if not sub:
        raise NotFoundError(detail="Submission not found")
    if current_user.role == "STUDENT" and sub.user_id != current_user.id:
        raise PermissionDeniedError(detail="Permission denied to access this submission")

    if not sub.ast_json:
        raise BadRequestError(detail="Submission structural AST data is corrupt or missing.")

    # Read original source file
    try:
        with open(sub.file_path, "r", encoding="utf-8", errors="ignore") as f:
            code_content = f.read()
    except Exception as e:
        raise BadRequestError(detail=f"Unable to read file content: {str(e)}")

    # 1. Defect Detection Engine
    defect_service = DefectDetectionService()
    defects = defect_service.analyze_submission(sub.id, sub.ast_json, code_content)
    
    saved_defects = []
    existing_defects = await defect_repo.get_defects_by_submission(sub.id)
    if not existing_defects:
        for defect in defects:
            d = await defect_repo.create_defect(defect)
            saved_defects.append(d)
    else:
        saved_defects = existing_defects

    # 2. Similarity Checks (against previous files in repository)
    all_subs = await sub_repo.list_all()
    similarity_service = SimilarityService()
    
    saved_similarities = []
    existing_sims = await sim_repo.get_similarity_for_submission(sub.id)
    if not existing_sims:
        for other in all_subs:
            # Bypass self-comparison and only check structural AST matches
            if other.id != sub.id and other.ast_json:
                sim_result = similarity_service.compare_submissions(
                    submission_a_id=sub.id,
                    ast_a=sub.ast_json,
                    submission_b_id=other.id,
                    ast_b=other.ast_json
                )
                # Keep comparisons that show logic overlap exceeding 15%
                if sim_result.total_similarity > 0.15:
                    s = await sim_repo.create_similarity_record(sim_result)
                    saved_similarities.append(s)
    else:
        saved_similarities = existing_sims

    # 3. Gemini / Structural AI review
    ai_service = AIService()
    existing_ai = await ai_repo.get_by_submission_id(sub.id)
    
    is_outdated_cached = existing_ai and (
        "Local Sandbox Mode" in str(existing_ai.design_smells) or
        "operating in offline sandbox mode" in existing_ai.summary or
        "Configure GEMINI_API_KEY" in str(existing_ai.refactoring_tips) or
        "Failed to query Gemini API" in existing_ai.summary or
        "API key not valid" in existing_ai.summary
    )

    if not existing_ai or is_outdated_cached:
        ai_data = await ai_service.analyze_code(code_content, sub.language)
        ai_explanation = AIExplanation(
            id=existing_ai.id if existing_ai else uuid.uuid4().hex,
            submission_id=sub.id,
            summary=ai_data.get("summary", "Pedagogical explanation completed."),
            design_smells=ai_data.get("design_smells", []),
            refactoring_tips=ai_data.get("refactoring_tips", [])
        )
        if not existing_ai:
            saved_ai = await ai_repo.create_explanation(ai_explanation)
        else:
            saved_ai = await ai_repo.update_explanation(ai_explanation)
    else:
        saved_ai = existing_ai

    # Finalize status mapping
    sub.status = "COMPLETED"
    await sub_repo.update(sub)

    return {
        "submission": sub,
        "defects": saved_defects,
        "similarity": saved_similarities,
        "ai_explanation": saved_ai
    }

@router.get("/result/{submission_id}", response_model=AnalysisResultResponse)
async def get_analysis_result(
    submission_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Retrieves computed analysis reports (similarities, defects, and AI review data)."""
    sub_repo = SubmissionRepository(db)
    sim_repo = SimilarityRepository(db)
    defect_repo = DefectRepository(db)
    ai_repo = AIExplanationRepository(db)

    sub = await sub_repo.get_by_id(submission_id)
    if not sub:
        raise NotFoundError(detail="Submission not found")
    if current_user.role == "STUDENT" and sub.user_id != current_user.id:
        raise PermissionDeniedError(detail="Permission denied to access this submission result")

    defects = await defect_repo.get_defects_by_submission(sub.id)
    similarity = await sim_repo.get_similarity_for_submission(sub.id)
    ai_explanation = await ai_repo.get_by_submission_id(sub.id)

    is_outdated_cached = ai_explanation and (
        "Local Sandbox Mode" in str(ai_explanation.design_smells) or
        "operating in offline sandbox mode" in ai_explanation.summary or
        "Configure GEMINI_API_KEY" in str(ai_explanation.refactoring_tips) or
        "Failed to query Gemini API" in ai_explanation.summary or
        "API key not valid" in ai_explanation.summary
    )

    if not ai_explanation or is_outdated_cached:
        try:
            with open(sub.file_path, "r", encoding="utf-8", errors="ignore") as f:
                code_content = f.read()
        except Exception:
            code_content = ""

        ai_service = AIService()
        ai_data = await ai_service.analyze_code(code_content, sub.language)
        new_exp = AIExplanation(
            id=ai_explanation.id if ai_explanation else uuid.uuid4().hex,
            submission_id=sub.id,
            summary=ai_data.get("summary", "Pedagogical explanation completed."),
            design_smells=ai_data.get("design_smells", []),
            refactoring_tips=ai_data.get("refactoring_tips", [])
        )
        if not ai_explanation:
            ai_explanation = await ai_repo.create_explanation(new_exp)
        else:
            ai_explanation = await ai_repo.update_explanation(new_exp)

    return {
        "submission": sub,
        "defects": defects,
        "similarity": similarity,
        "ai_explanation": ai_explanation
    }

@router.post("/ai-signals/{submission_id}")
async def analyze_ai_synthetic_signals(
    submission_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Analyzes AST token Shannon entropy, textbook identifier density, and AI code generation signals."""
    from app.modules.ai_signals.syntactic_entropy import SyntacticAIEntropyAnalyzer
    sub_repo = SubmissionRepository(db)
    sub = await sub_repo.get_by_id(submission_id)
    if not sub:
        raise NotFoundError(detail="Submission not found")

    try:
        with open(sub.file_path, "r", encoding="utf-8", errors="ignore") as f:
            code_content = f.read()
    except Exception:
        code_content = ""

    analyzer = SyntacticAIEntropyAnalyzer()
    ai_metrics = analyzer.analyze_code_ai_signals(code_content, sub.language)

    return {
        "submission_id": sub.id,
        "filename": sub.filename,
        "language": sub.language,
        "metrics": ai_metrics
    }

