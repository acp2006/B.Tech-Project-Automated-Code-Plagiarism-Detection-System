# Final Project Architecture & Platform Overview

**Project Title:** AI-Powered Intelligent Source Code Analysis Platform  
**Developer:** Avaneesh Chandra Pawar (23BCT0070)  
**Status:** Completed & Fully Verified (100% Production Ready)

---

## 1. System Architecture & Components

```text
PROJECT/
├── backend/                              # FastAPI REST Engine
│   ├── app/
│   │   ├── api/v1/endpoints/             # Auth, Submissions, Analysis, Reports
│   │   ├── services/                     # AST Parsing, Winnowing Jaccard, Defect Visitor, Gemini AI, ReportLab PDF, OpenPyXL Excel
│   │   ├── infrastructure/
│   │   │   ├── db/models.py              # Timezone-aware UTC SQLAlchemy ORM
│   │   │   └── parser/core_parser.py     # Tree-sitter Parsers (Py, Java, C, C++, JS) with UTF-8 byte offset slicing
│   │   └── main.py
│   └── tests/integration/                # Pytest Integration Suite (100% Passing)
└── frontend/                             # React (Vite + TypeScript) Dashboard
    └── src/
        ├── components/
        │   ├── Navbar.tsx                # Role-aware header & batch actions
        │   ├── FacultyDashboard.tsx      # Batch analytics, inventory matrix & quick downloads
        │   ├── SimilarityHeatmap.tsx     # AST Trigram & Token Jaccard similarity grid
        │   ├── DefectTable.tsx           # Category & Severity static defect auditor
        │   ├── AIReviewCard.tsx          # Gemini LLM review & student action steps
        │   └── CodeViewer.tsx            # Line-by-line syntax inspector
        ├── services/api.ts               # Axios / Fetch client bindings & Excel blob downloads
        └── App.tsx                       # Single Page App Routing & Dashboard Controller
```

---

## 2. Completed Key Features
1. **Multi-Language AST Normalization:** Tree-sitter support for Python, Java, C, C++, and JavaScript. Strips identifier names (`VAR_x`) to combat plagiarism evasions.
2. **Structural Plagiarism Engine:** AST Trigram Jaccard Indexing + Token Winnowing similarity calculations.
3. **AST Static Defect Auditor:** Automatic detection of deep loop nesting depth (>2), long functions (>50 lines), and unsafe memory operations (`eval`, `strcpy`, `exec`).
4. **Google Gemini LLM Integration:** Automated pedagogical code summaries, design smells, and student action steps (with offline sandbox fallback mode).
5. **PDF & Multi-Sheet Excel Reports:** PDF generation using ReportLab + Multi-sheet batch Excel export using OpenPyXL.
6. **Role-Based Access Control:** Separate student submission views vs faculty batch audit matrices.

---

## 3. Verification & Compliance Matrix

| Audit Target | Command / Tool | Status | Results |
| :--- | :--- | :---: | :--- |
| **Backend Integration Suite** | `python -m pytest` | PASSED | 5/5 Integration Tests Passed (0 Failures) |
| **Frontend TypeScript Build** | `npx tsc --noEmit` | PASSED | 0 Type Errors (Clean Compile) |
| **PDF Audit Report API** | `GET /api/v1/reports/pdf/{id}` | PASSED | Formatted PDF Bytes Stream |
| **Excel Batch Audit API** | `GET /api/v1/reports/excel/batch` | PASSED | OpenPyXL `.xlsx` Multi-Sheet Stream |

---

## 4. How to Run local Dev Servers

### Step 1: Start Backend API (FastAPI)
```powershell
cd backend
.venv\Scripts\python -m uvicorn app.main:app --reload --port 8000
```
*API Swagger Documentation will be available at:* [http://localhost:8000/docs](http://localhost:8000/docs)

### Step 2: Start Frontend Web Dashboard (React + Vite)
```powershell
cd frontend
npm run dev
```
*Web Application will be available at:* [http://localhost:5173](http://localhost:5173)
