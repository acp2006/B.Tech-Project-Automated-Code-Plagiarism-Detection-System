import time
from typing import Dict, Any
from app.core.parser import ASTStructureEngine
from app.core.semantic import SemanticPlagiarismEngine

try:
    from celery import Celery
    CELERY_AVAILABLE = True
except ImportError:
    CELERY_AVAILABLE = False

# Configure Celery to utilize a local open-source Redis broker
if CELERY_AVAILABLE:
    celery_worker = Celery(
        "plagiarism_pipeline",
        broker="redis://localhost:6379/0",
        backend="redis://localhost:6379/0"
    )
else:
    celery_worker = None

# Initialize engines inside worker cache memory
ast_engine = ASTStructureEngine()
ai_engine = SemanticPlagiarismEngine()

def process_submission_pipeline(student_id: str, language: str, code_text: str) -> Dict[str, Any]:
    """
    Executes intensive structural AST and AI matching in the background worker.
    """
    print(f"[Worker] Starting background validation analysis for: {student_id}")

    # --- PHASE 1: Structural Signature Mapping ---
    try:
        ast_signature = ast_engine.generate_ast_string(code_text, language)
        print(f"[Worker] Structural AST Signature Generated: {ast_signature[:30]}...")
    except Exception as e:
        ast_signature = "PARSING_ERROR"
        print(f"[Worker] AST Error: {str(e)}")

    # --- PHASE 2: AI Vector Database Validation ---
    # 1. Run scanner to check against past files in database
    ai_flags = ai_engine.scan_for_ai_plagiarism(student_id, code_text)

    # 2. Add this student's new file to database so future students are checked against it
    ai_engine.index_submission(student_id, code_text)

    # --- PHASE 3: Compile Analysis Results ---
    analysis_report = {
        "student_id": student_id,
        "language": language,
        "structural_signature": ast_signature,
        "ai_semantic_flags": ai_flags,
        "processed_timestamp": time.time(),
        "status": "COMPLETED"
    }

    print(f"[Worker] Analysis Complete for {student_id}. Found matches: {len(ai_flags)}")
    return analysis_report

if CELERY_AVAILABLE and celery_worker:
    process_submission_task = celery_worker.task(name="pipeline.process_submission")(process_submission_pipeline)
