import pytest
from app.modules.reports.pdf_generator import PDFReportGenerator
from app.modules.reports.excel_generator import ExcelBatchReportGenerator
from app.modules.reports.csv_generator import CSVBatchReportGenerator
from app.modules.reports.report_service import MultiFormatReportService

def test_pdf_report_generator():
    gen = PDFReportGenerator()
    submission = {"id": "sub1", "filename": "solution.py", "language": "Python", "status": "COMPLETED"}
    defects = [{"line_number": 5, "severity": "HIGH", "rule_id": "DEEP_LOOPS", "category": "COMPLEXITY", "description": "Deep loops"}]
    similarities = [{"id": "sim1", "submission_a_id": "sub1", "submission_b_id": "sub2", "total_similarity": 0.85}]

    buf = gen.generate_pdf_report(submission, defects, similarities)
    assert buf is not None
    assert len(buf.getvalue()) > 0

def test_excel_batch_report_generator():
    gen = ExcelBatchReportGenerator()
    submissions = [{"id": "sub1", "user_id": "u1", "filename": "solution.py", "language": "Python", "status": "COMPLETED", "created_at": "2026-08-01"}]
    similarities = [{"id": "sim1", "submission_a_id": "sub1", "submission_b_id": "sub2", "ast_similarity": 0.8, "tokens_similarity": 0.9, "total_similarity": 0.85}]
    defects = [{"id": "d1", "submission_id": "sub1", "rule_id": "LONG_FN", "category": "SMELL", "severity": "LOW", "line_number": 12, "description": "Long function"}]

    buf = gen.generate_excel_batch_report(submissions, similarities, defects)
    assert buf is not None
    assert len(buf.getvalue()) > 0

def test_csv_batch_report_generator():
    gen = CSVBatchReportGenerator()
    submissions = [{"id": "sub1", "user_id": "u1", "filename": "solution.py", "language": "Python", "status": "COMPLETED", "created_at": "2026-08-01"}]
    defects = [{"submission_id": "sub1"}]

    out = gen.generate_csv_batch_report(submissions, defects)
    content = out.getvalue()
    assert "submission_id" in content
    assert "sub1" in content

def test_multi_format_report_service():
    service = MultiFormatReportService()
    submission = {"id": "sub1", "filename": "solution.py", "language": "Python"}
    
    pdf_buf = service.build_pdf_report(submission, [], [])
    assert len(pdf_buf.getvalue()) > 0

    excel_buf = service.build_excel_report([submission], [], [])
    assert len(excel_buf.getvalue()) > 0

    csv_out = service.build_csv_report([submission], [])
    assert len(csv_out.getvalue()) > 0
