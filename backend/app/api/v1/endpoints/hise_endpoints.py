from fastapi import APIRouter, Depends
from pydantic import BaseModel
from typing import Any, Dict, List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.infrastructure.db.connection import get_db
from app.infrastructure.repositories.submission_repository import SubmissionRepository
from app.modules.similarity.comparison_service import StructuralSimilarityEngineService
from app.infrastructure.db.models import SubmissionDB, HISEComparisonDB

router = APIRouter()
similarity_service = StructuralSimilarityEngineService()

# In-memory persistent review storage fallback
FACULTY_REVIEWS_CACHE: Dict[str, Dict[str, Any]] = {}

class CompareRequest(BaseModel):
    submission_a_id: str
    submission_b_id: str

class ReviewSaveRequest(BaseModel):
    pair_id: str
    status: str  # "UNREVIEWED", "UNDER_REVIEW", "FLAGGED", "CLEARED", "REQUIRES_FURTHER_REVIEW"
    notes: Optional[str] = ""

@router.get("/matrix")
async def get_hise_matrix(db: AsyncSession = Depends(get_db)):
    """Computes and returns pairwise structural similarity matrix for all real uploaded submissions."""
    repo = SubmissionRepository(db)
    submissions = await repo.list_all()

    sub_list = [
        {"id": s.id, "filename": s.filename, "language": s.language}
        for s in submissions
    ]

    pairs = []
    for i in range(len(submissions)):
        for j in range(i + 1, len(submissions)):
            sub_a = submissions[i]
            sub_b = submissions[j]

            if sub_a.ast_json and sub_b.ast_json:
                comp_res = similarity_service.compare_submissions(
                    submission_a_id=sub_a.id,
                    ast_a=sub_a.ast_json,
                    submission_b_id=sub_b.id,
                    ast_b=sub_b.ast_json
                )
                raw_score = comp_res.get("similarity_score", 0)
                total_score = round(raw_score * 100, 1)
                sub_scores = comp_res.get("sub_scores", {})
            else:
                total_score = 0.0
                sub_scores = {}

            risk_level = "NO SIGNIFICANT MATCH"
            confidence = "HIGH"
            if total_score >= 85.0:
                risk_level = "CRITICAL REVIEW"
                confidence = "VERY_HIGH"
            elif total_score >= 70.0:
                risk_level = "HIGH REVIEW PRIORITY"
                confidence = "HIGH"
            elif total_score >= 50.0:
                risk_level = "MODERATE REVIEW PRIORITY"
                confidence = "MEDIUM"
            elif total_score >= 25.0:
                risk_level = "LOW REVIEW PRIORITY"
                confidence = "LOW"

            pair_id = f"{sub_a.id}_{sub_b.id}"
            saved_review = FACULTY_REVIEWS_CACHE.get(pair_id, {"status": "UNREVIEWED", "notes": ""})

            pairs.append({
                "id": pair_id,
                "submission_a_id": sub_a.id,
                "submission_a": sub_a.filename,
                "submission_b_id": sub_b.id,
                "submission_b": sub_b.filename,
                "score_pct": total_score,
                "risk_level": risk_level,
                "confidence": confidence,
                "sub_scores": sub_scores,
                "review_status": saved_review["status"],
                "review_notes": saved_review["notes"]
            })

    # Sort pairs by highest similarity score first
    pairs.sort(key=lambda x: x["score_pct"], reverse=True)

    return {
        "submissions": sub_list,
        "pairs": pairs
    }

@router.get("/risk/high")
async def get_high_risk_cases(db: AsyncSession = Depends(get_db)):
    """Retrieves high-risk and critical plagiarism cases from live uploaded submissions."""
    matrix_data = await get_hise_matrix(db)
    all_pairs = matrix_data.get("pairs", [])

    # Filter pairs with score >= 35%
    high_risk_pairs = [p for p in all_pairs if p["score_pct"] >= 35.0]

    return {
        "high_risk_count": len(high_risk_pairs),
        "cases": high_risk_pairs
    }

@router.post("/compare")
async def compare_submissions_hise(body: CompareRequest, db: AsyncSession = Depends(get_db)):
    """Executes multi-layer HISE comparison for two submissions."""
    repo = SubmissionRepository(db)
    sub_a = await repo.get_by_id(body.submission_a_id)
    sub_b = await repo.get_by_id(body.submission_b_id)

    if not sub_a or not sub_b:
        return {"error": "Submission not found"}

    return similarity_service.compare_submissions(
        submission_a_id=sub_a.id,
        ast_a=sub_a.ast_json or {},
        submission_b_id=sub_b.id,
        ast_b=sub_b.ast_json or {}
    )

@router.post("/review")
async def save_faculty_review(body: ReviewSaveRequest):
    """Saves persistent faculty review decision status and decision rationale notes."""
    FACULTY_REVIEWS_CACHE[body.pair_id] = {
        "status": body.status,
        "notes": body.notes or ""
    }
    return {
        "status": "success",
        "pair_id": body.pair_id,
        "review_status": body.status,
        "review_notes": body.notes
    }

@router.get("/investigation/{submission_a_id}/{submission_b_id}")
async def get_investigation_detail(submission_a_id: str, submission_b_id: str, db: AsyncSession = Depends(get_db)):
    """Retrieves deep investigation details for a specific pairwise comparison."""
    repo = SubmissionRepository(db)
    sub_a = await repo.get_by_id(submission_a_id)
    sub_b = await repo.get_by_id(submission_b_id)

    if not sub_a or not sub_b:
        return {"error": "Submission pair not found"}

    code_a = ""
    code_b = ""
    try:
        with open(sub_a.file_path, "r", encoding="utf-8", errors="ignore") as f:
            code_a = f.read()
    except Exception:
        pass

    try:
        with open(sub_b.file_path, "r", encoding="utf-8", errors="ignore") as f:
            code_b = f.read()
    except Exception:
        pass

    comp_res = similarity_service.compare_submissions(
        submission_a_id=sub_a.id,
        ast_a=sub_a.ast_json or {},
        submission_b_id=sub_b.id,
        ast_b=sub_b.ast_json or {}
    )

    pair_id = f"{sub_a.id}_{sub_b.id}"
    saved_review = FACULTY_REVIEWS_CACHE.get(pair_id, {"status": "UNREVIEWED", "notes": ""})

    raw_score = comp_res.get("similarity_score", 0)
    score_pct = round(raw_score * 100, 1)

    risk_level = "NO SIGNIFICANT MATCH"
    confidence = "HIGH"
    if score_pct >= 85.0:
        risk_level = "CRITICAL REVIEW"
        confidence = "VERY_HIGH"
    elif score_pct >= 70.0:
        risk_level = "HIGH REVIEW PRIORITY"
        confidence = "HIGH"
    elif score_pct >= 50.0:
        risk_level = "MODERATE REVIEW PRIORITY"
        confidence = "MEDIUM"
    elif score_pct >= 25.0:
        risk_level = "LOW REVIEW PRIORITY"
        confidence = "LOW"

    return {
        "pair_id": pair_id,
        "submission_a": {
            "id": sub_a.id,
            "filename": sub_a.filename,
            "language": sub_a.language,
            "code": code_a
        },
        "submission_b": {
            "id": sub_b.id,
            "filename": sub_b.filename,
            "language": sub_b.language,
            "code": code_b
        },
        "score_pct": score_pct,
        "risk_level": risk_level,
        "confidence": confidence,
        "sub_scores": comp_res.get("sub_scores", {}),
        "matched_components": comp_res.get("matched_components", {}),
        "explanation_data": comp_res.get("explanation_data", {}),
        "review_status": saved_review["status"],
        "review_notes": saved_review["notes"]
    }

@router.get("/network-graph")
async def get_network_graph(threshold: float = 0.50, db: AsyncSession = Depends(get_db)):
    """Computes full graph topology and executes Bellman-Ford negative cycle collusion detection."""
    from app.modules.similarity.bellman_ford_detector import BellmanFordCollusionDetector
    matrix_data = await get_hise_matrix(db)
    submissions = matrix_data.get("submissions", [])
    pairs = matrix_data.get("pairs", [])

    detector = BellmanFordCollusionDetector(threshold=threshold)
    graph_result = detector.detect_collusion_cycles(
        nodes=submissions,
        pairwise_similarities=pairs
    )

    return graph_result

@router.get("/bellman-ford/cycles")
async def get_bellman_ford_cycles(threshold: float = 0.65, db: AsyncSession = Depends(get_db)):
    """Executes Bellman-Ford negative cycle analysis over transformed similarity matrix."""
    from app.modules.similarity.bellman_ford_detector import BellmanFordCollusionDetector
    matrix_data = await get_hise_matrix(db)
    submissions = matrix_data.get("submissions", [])
    pairs = matrix_data.get("pairs", [])

    detector = BellmanFordCollusionDetector(threshold=threshold)
    result = detector.detect_collusion_cycles(
        nodes=submissions,
        pairwise_similarities=pairs
    )

    return {
        "threshold": threshold,
        "total_cycles_detected": result["total_cycles"],
        "has_collusion_rings": result["has_collusion"],
        "cycles": result["cycles"],
        "algorithm": "Bellman-Ford Negative Weight Cycle Relaxation O(V*E)"
    }

