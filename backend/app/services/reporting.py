from io import BytesIO
from typing import Any, Dict, List, Optional
from app.modules.reports.pdf_generator import PDFReportGenerator
from app.modules.reports.excel_generator import ExcelBatchReportGenerator
from app.domain.models.models import Submission, Defect, AIExplanation, SimilarityResult

class ReportingService:
    def __init__(self):
        self.pdf_gen = PDFReportGenerator()
        self.excel_gen = ExcelBatchReportGenerator()

    def generate_pdf_report(
        self,
        submission: Any,
        defects: List[Any],
        similarity_results: List[Any],
        ai_explanation: Optional[Any] = None
    ) -> bytes:
        """Generates an official institutional PDF audit certificate."""
        sub_dict = {
            "id": getattr(submission, "id", "sub_1"),
            "filename": getattr(submission, "filename", "submission.py"),
            "language": getattr(submission, "language", "python"),
            "status": getattr(submission, "status", "COMPLETED")
        }
        defects_dict = [
            {
                "id": getattr(d, "id", "def_1"),
                "category": getattr(d, "category", "SMELL"),
                "severity": getattr(d, "severity", "LOW"),
                "line_number": getattr(d, "line_number", 1),
                "description": getattr(d, "description", "")
            }
            for d in defects
        ]
        sims_dict = [
            {
                "id": getattr(s, "id", "sim_1"),
                "submission_a_id": getattr(s, "submission_a_id", ""),
                "submission_b_id": getattr(s, "submission_b_id", ""),
                "total_similarity": getattr(s, "total_similarity", 0.0),
                "ast_similarity": getattr(s, "ast_similarity", 0.0),
                "tokens_similarity": getattr(s, "tokens_similarity", 0.0)
            }
            for s in similarity_results
        ]

        buf = self.pdf_gen.generate_pdf_report(
            submission=sub_dict,
            defects=defects_dict,
            similarities=sims_dict
        )
        return buf.getvalue()

    def generate_excel_batch_report(
        self,
        submissions: List[Any],
        similarity_results: List[Any],
        all_defects: List[Any]
    ) -> bytes:
        """Generates a 5-sheet institutional assessment workbook."""
        sub_dicts = [
            {
                "id": getattr(s, "id", ""),
                "user_id": getattr(s, "user_id", ""),
                "filename": getattr(s, "filename", ""),
                "language": getattr(s, "language", ""),
                "status": getattr(s, "status", ""),
                "created_at": str(getattr(s, "created_at", ""))
            }
            for s in submissions
        ]
        sim_dicts = [
            {
                "id": getattr(s, "id", ""),
                "submission_a_id": getattr(s, "submission_a_id", ""),
                "submission_b_id": getattr(s, "submission_b_id", ""),
                "total_similarity": getattr(s, "total_similarity", 0.0),
                "ast_similarity": getattr(s, "ast_similarity", 0.0),
                "tokens_similarity": getattr(s, "tokens_similarity", 0.0)
            }
            for s in similarity_results
        ]
        defect_dicts = [
            {
                "id": getattr(d, "id", ""),
                "submission_id": getattr(d, "submission_id", ""),
                "rule_id": getattr(d, "rule_id", ""),
                "category": getattr(d, "category", ""),
                "severity": getattr(d, "severity", ""),
                "line_number": getattr(d, "line_number", 1),
                "description": getattr(d, "description", "")
            }
            for d in all_defects
        ]

        buf = self.excel_gen.generate_excel_batch_report(
            submissions=sub_dicts,
            similarities=sim_dicts,
            defects=defect_dicts
        )
        return buf.getvalue()
