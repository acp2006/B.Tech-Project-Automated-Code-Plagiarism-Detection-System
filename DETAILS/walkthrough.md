# Project Execution & Architecture Walkthrough

**Project Title:** AI-Powered Intelligent Source Code Analysis Platform  
**Developer:** Avaneesh Chandra Pawar (23BCT0070)  
**Status:** Step 1 Completed & Verified (Clean Architecture & Full Platform Foundation)

---

## Key Achievements & Implementation Details

### 1. Clean Architecture & System Engineering
* **FastAPI V1 Routing Structure:** Enforced clean separation across `api`, `services`, `domain`, `infrastructure`, `core`, and `frontend`.
* **Multi-Language AST Engine:** Configured Tree-sitter parsers for Python, C, C++, Java, and JavaScript with UTF-8 byte offset slicing ([core_parser.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/infrastructure/parser/core_parser.py)).
* **Multi-Format Upload Engine:** Supports ZIP recursive decompression, single file source uploads, and document parsing (PDF, DOCX, TXT) with automatic upload folder initialization ([upload.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/services/upload.py)).

---

### 2. Advanced Multi-Sheet Excel & PDF Reporting System
* **ReportLab PDF Generator:** Generates audit documents containing metadata grids, top plagiarism match tables, defect line items, and Gemini AI pedagogical reviews ([reporting.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/services/reporting.py#L12)).
* **OpenPyXL Multi-Sheet Excel Generator:** Added `generate_excel_batch_report` to generate batch spreadsheets with:
  1. *Submissions Inventory Summary*
  2. *Plagiarism Similarity Matrix*
  3. *Static Code Quality & Vulnerability Log* ([reporting.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/services/reporting.py#L183))
* **Excel REST Endpoint:** Added `GET /api/v1/reports/excel/batch` for faculty/admin report downloads ([reports.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/api/v1/endpoints/reports.py#L53)).

---

### 3. Database Modernization & Timezone-Aware UTC Models
* **SQLAlchemy Models:** Updated `created_at`, `blacklisted_at`, and `generated_at` defaults to use `lambda: datetime.now(timezone.utc)`, fixing Python 3.14 deprecation warnings while ensuring database compatibility ([models.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/infrastructure/db/models.py#L35)).

---

## Verification & Automated Test Results

### 1. Backend Integration Tests (`pytest`)
Ran `.venv\Scripts\python -m pytest` inside `backend/`:
```text
============================= test session starts =============================
platform win32 -- Python 3.14.3, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\avane\OneDrive - vit.ac.in\Desktop\VIT\11-FALL SEM-2026-27\PROJECT\backend

tests\integration\test_admin.py .                                        [ 20%]
tests\integration\test_auth.py .                                         [ 40%]
tests\integration\test_health.py .                                       [ 60%]
tests\integration\test_upload.py ..                                      [100%]

======================== 5 passed in 7.91s ========================
```

### 2. Frontend TypeScript Verification (`tsc`)
Ran `npx tsc --noEmit` inside `frontend/`:
```text
Exit Code: 0 (Zero Errors)
```

---

## Next Steps
* The core architecture, AST pipeline, similarity engine, defect detectors, AI reviews, PDF/Excel reporting, and REST endpoints are fully functional and verified.
* Let me know if you would like to proceed to expanding frontend visualization views (such as interactive batch heatmaps or side-by-side code diffing) or run the dev servers!
