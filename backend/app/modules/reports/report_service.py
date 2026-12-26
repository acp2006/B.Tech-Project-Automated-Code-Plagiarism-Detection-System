import io
from typing import Any, Dict, List, Optional
from app.modules.reports.pdf_generator import PDFReportGenerator
from app.modules.reports.excel_generator import ExcelBatchReportGenerator
from app.modules.reports.csv_generator import CSVBatchReportGenerator

class MultiFormatReportService:
    """Orchestrator for PDF, Excel, and CSV multi-format report export engines."""

    def __init__(self):
        self.pdf_generator = PDFReportGenerator()
        self.excel_generator = ExcelBatchReportGenerator()
        self.csv_generator = CSVBatchReportGenerator()

    def build_pdf_report(
        self,
        submission: Dict[str, Any],
        defects: List[Dict[str, Any]],
        similarities: List[Dict[str, Any]],
        ai_explanation: Optional[Dict[str, Any]] = None
    ) -> io.BytesIO:
        return self.pdf_generator.generate_pdf_report(submission, defects, similarities, ai_explanation)

    def build_excel_report(
        self,
        submissions: List[Dict[str, Any]],
        similarities: List[Dict[str, Any]],
        defects: List[Dict[str, Any]]
    ) -> io.BytesIO:
        return self.excel_generator.generate_excel_batch_report(submissions, similarities, defects)

    def build_csv_report(
        self,
        submissions: List[Dict[str, Any]],
        defects: List[Dict[str, Any]]
    ) -> io.StringIO:
        return self.csv_generator.generate_csv_batch_report(submissions, defects)
