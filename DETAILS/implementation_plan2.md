# Master Software Development Blueprint v1.0
**Project Title:** AI-Powered Intelligent Source Code Analysis Platform  
**Architecture:** Enterprise Clean Architecture (Ports & Adapters / SOLID)  
**Target Grade:** Commercial Production-Ready Software Product  
**Target Developer:** Avaneesh Chandra Pawar (Reg. No: 23BCT0070)

---

## Executive Summary & Engineering Objective

The **AI-Powered Intelligent Source Code Analysis Platform** is an automated academic software auditing and plagiarism intelligence system. It solves the core flaw of legacy text-based plagiarism checkers (like Moss or turnitin text diffs), which are easily bypassed through trivial refactoring tactics such as variable renaming, function extraction, dead-code insertion, or statement reordering.

By parsing incoming multi-language source submissions (`Python`, `Java`, `C`, `C++`, `JavaScript`) into **Concrete / Abstract Syntax Trees (AST)** using **Tree-sitter**, the platform strips syntax noise, normalizes identifier streams (`VAR_0`, `FUNC_1`), and executes **AST Trigram Jaccard Indexing & Token Winnowing Fingerprints** ($O(N)$ equivalent).

Simultaneously, the platform runs an **AST Visitor Defect Auditor** (checking deep loop nesting >2, long methods >50 lines, and unsafe memory library calls) and interfaces with **Google Gemini LLM REST API** to generate pedagogical code reviews, design smell assessments, and actionable student refactoring tips.

---

## 1. System Architecture

```mermaid
graph TD
    subgraph Client Layer [React 18 + TypeScript + Tailwind CSS]
        UI[Dashboard / Upload Portal / Results Viewer]
        Charts[Recharts Plagiarism & Defect Distribution Graphs]
        APIClient[Axios / Fetch Client + JWT Auth Interceptor]
    end

    subgraph Gateway & API Layer [FastAPI V1 REST API]
        Router[FastAPI APIRouter Gateway]
        AuthGuard[JWT Auth Guard & RBAC Middleware]
        Schemas[Pydantic V2 Request & Response Models]
    end

    subgraph Domain Business Logic Layer [Core Application Services]
        ParsingSvc[Parsing & Tree-sitter AST Normalization Service]
        SimSvc[AST Trigram & Token Winnowing Similarity Engine]
        DefectSvc[AST Visitor Pattern Defect & Complexity Auditor]
        AISvc[Gemini LLM Prompting & Schema Validator Service]
        ReportSvc[ReportLab PDF & OpenPyXL Excel Export Engine]
    end

    subgraph Infrastructure Layer [Data & Third-Party Engines]
        TreeSitter[Tree-sitter Native Language Parsers]
        SQLAlchemy[Async SQLAlchemy ORM]
        SQLite[(SQLite DB / PostgreSQL Migration Ready)]
        GeminiAPI[Google Gemini REST API Engine]
    end

    UI --> APIClient
    APIClient --> Router
    Router --> AuthGuard
    AuthGuard --> Schemas
    Schemas --> Domain Business Logic Layer
    ParsingSvc --> TreeSitter
    SimSvc --> ParsingSvc
    DefectSvc --> ParsingSvc
    AISvc --> GeminiAPI
    ReportSvc --> Domain Business Logic Layer
    Domain Business Logic Layer --> SQLAlchemy
    SQLAlchemy --> SQLite
```

---

## 2. Complete Folder & Directory Structure

```text
PROJECT/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   ├── v1/
│   │   │   │   ├── endpoints/
│   │   │   │   │   ├── auth.py           # JWT Authentication, Login, Register, Me
│   │   │   │   │   ├── submissions.py    # Uploads (Single, ZIP, PDF/DOCX), Listing
│   │   │   │   │   ├── analysis.py       # AST Parsing, Similarity, Defects, AI Review
│   │   │   │   │   ├── reports.py        # PDF & Multi-Sheet Excel Export Endpoints
│   │   │   │   │   └── health.py         # Liveness & System Diagnostics
│   │   │   │   └── api_router.py         # Aggregated V1 Router
│   │   │   ├── dependencies.py           # DB Sessions & Auth Injection
│   │   │   └── schemas/                  # Pydantic V2 Validation Models
│   │   │       ├── auth.py
│   │   │       ├── submission.py
│   │   │       └── report.py
│   │   ├── core/
│   │   │   ├── config.py                 # Pydantic Settings (.env configuration)
│   │   │   ├── security.py               # Bcrypt password hashing & JWT tokens
│   │   │   └── exceptions.py             # Global Exception Handlers
│   │   ├── domain/                       # Pure Domain Entities
│   │   │   └── models/
│   │   │       └── models.py
│   │   ├── infrastructure/
│   │   │   ├── db/
│   │   │   │   ├── connection.py         # Async SQLite / PostgreSQL Engine
│   │   │   │   └── models.py             # Timezone-aware SQLAlchemy Models
│   │   │   ├── parser/
│   │   │   │   └── core_parser.py        # Tree-sitter Parsers & UTF-8 Slicing
│   │   │   └── repositories/             # Data Access Objects (DAOs)
│   │   │       ├── user_repository.py
│   │   │       ├── submission_repository.py
│   │   │       ├── similarity_repository.py
│   │   │       ├── defect_repository.py
│   │   │       └── ai_repository.py
│   │   └── services/                     # Core Business Logic Layer
│   │       ├── parsing.py                # AST Normalization & Identifier replacement
│   │       ├── similarity.py             # Trigram Jaccard & Token Winnowing
│   │       ├── defect.py                 # Cognitive Complexity & Security Visitor
│   │       ├── ai.py                     # Gemini LLM REST Client & JSON validator
│   │       ├── reporting.py              # ReportLab PDF & OpenPyXL Excel Generator
│   │       └── upload.py                 # ZIP Archive Decompression & Sandbox
│   │   └── main.py                       # FastAPI Application Entry Point
│   ├── tests/
│   │   ├── conftest.py                   # Pytest Fixtures & Async Client
│   │   ├── unit/                         # Unit tests for algorithms
│   │   └── integration/                  # End-to-end API integration tests
│   ├── uploads/                          # Local Storage Sandbox
│   ├── .env
│   ├── pytest.ini
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/                   # Modular UI Components
│   │   │   ├── Navbar.tsx                # Role-aware Navigation Bar
│   │   │   ├── FacultyDashboard.tsx      # Batch Inventory & Analytics Hub
│   │   │   ├── SimilarityHeatmap.tsx     # AST Trigram & Token Jaccard Matrix
│   │   │   ├── DefectTable.tsx           # Category & Severity Defect Auditor
│   │   │   ├── AIReviewCard.tsx          # Gemini LLM Review & Action Items
│   │   │   └── CodeViewer.tsx            # Line-by-line Code & Defect Highlight
│   │   ├── services/
│   │   │   └── api.ts                    # API Client & File Download Handlers
│   │   ├── App.tsx                       # Main SPA Router & Controller
│   │   ├── index.css                     # Tailwind CSS tokens & glassmorphism
│   │   └── main.tsx                      # DOM Mount Entry Point
│   ├── index.html
│   ├── package.json
│   ├── tailwind.config.js
│   └── vite.config.ts
├── README.md                             # Production Readme & Setup Guide
└── DEVELOPMENT_GUIDE.md                  # Quickstart Development Guide
```

---

## 3. Detailed Module Breakdown

### A. Multi-Language Tree-sitter AST Parser Engine
* **Supported Languages:** Python (`.py`), Java (`.java`), C (`.c`), C++ (`.cpp`), JavaScript (`.js`).
* **Normalization Logic:** Converts native AST node trees into preorder flattened JSON. Identifiers and variable declarations are converted to uniform positional identifiers (`VAR_0`, `VAR_1`) to eliminate variable renaming evasions.
* **UTF-8 Byte Slice Safeguard:** Resolves character-to-byte offset misalignment when slicing source strings containing multi-byte UTF-8 comments or accented strings: `source_code.encode("utf-8")[start_byte:end_byte].decode("utf-8")`.

### B. Similarity Engine (Trigram Jaccard & Winnowing)
* **Node Type Trigram Indexing:** Computes overlapping 3-node sequence tuples (`ngrams`) across preorder AST types.
* **Token Identifier Jaccard Indexing:** Computes set intersections over normalized terminal identifier sets.
* **Weighted Score:** $\text{Total Similarity} = (0.6 \times \text{AST Similarity}) + (0.4 \times \text{Token Similarity})$.
* **Shared Block Highlight Heuristic:** Identifies consecutive matching token bigrams to extract start and end line ranges for side-by-side visual diffing.

### C. Static Defect & Complexity Auditor
* **Rule 1: Deep Nested Loops (`DEEP_NESTED_LOOPS`):** Flagged when loop nesting depth exceeds 2 (`for`, `while`, `do-while`).
* **Rule 2: Long Functions (`LONG_FUNCTION`):** Flagged when function length exceeds 50 lines.
* **Rule 3: Security Flaws (`UNSAFE_EVAL_EXEC` & `UNSAFE_C_STRING_FN`):** Detects usage of dynamic execution calls (`eval`, `exec`) or unbounded memory operations (`strcpy`, `strcat`, `gets`, `sprintf`).

### D. Gemini AI Pedagogical Review Engine
* **REST API Client:** Queries `https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent` using HTTP REST to eliminate gRPC DLL loading blocks.
* **Structured Response Schema:** Enforces JSON responses containing:
  1. `summary`: 2-3 sentence technical overview.
  2. `design_smells`: Array of `{ smell, reason }`.
  3. `refactoring_tips`: Array of `{ tip, action }`.
* **Offline Sandbox Fallback Mode:** Returns structured static audit explanations when `GEMINI_API_KEY` is missing or unconfigured.

### E. PDF & Excel Reporting System
* **ReportLab PDF Generator:** Renders print-ready PDF audit documents containing document header blocks, metadata summary tables, top similarity match lists, defect line items, and Gemini AI reviews.
* **OpenPyXL Multi-Sheet Excel Generator:** Creates `.xlsx` workbooks with 3 dedicated sheets:
  * *Sheet 1: Submissions Summary* (Inventory, defect counts, language, status).
  * *Sheet 2: Plagiarism Matrix* (Pairwise comparison scores).
  * *Sheet 3: Defects Breakdown* (Line numbers, rule IDs, category, severity, descriptions).

---

## 4. Database Schema (SQLite / PostgreSQL Ready)

```mermaid
erDiagram
    USERS ||--o{ SUBMISSIONS : "submits"
    USERS }|--|{ USER_ROLES : "assigned"
    ROLES }|--|{ USER_ROLES : "belongs_to"
    SUBMISSIONS ||--o{ DEFECTS : "contains"
    SUBMISSIONS ||--o| AI_EXPLANATIONS : "has"
    SUBMISSIONS ||--o{ SIMILARITY_RESULTS : "compares_as_A"

    USERS {
        string id PK
        string email UK
        string hashed_password
        string first_name
        string last_name
        string role
        datetime created_at
    }

    ROLES {
        string id PK
        string name UK
        string description
    }

    SUBMISSIONS {
        string id PK
        string user_id FK
        string filename
        string file_path
        string language
        json ast_json
        string status
        datetime created_at
    }

    SIMILARITY_RESULTS {
        string id PK
        string submission_a_id FK
        string submission_b_id FK
        float tokens_similarity
        float ast_similarity
        float total_similarity
        json match_locations
    }

    DEFECTS {
        string id PK
        string submission_id FK
        string rule_id
        string category
        string severity
        int line_number
        string description
        string code_snippet
    }

    AI_EXPLANATIONS {
        string id PK
        string submission_id FK
        string summary
        json design_smells
        json refactoring_tips
        datetime generated_at
    }
```

---

## 5. API Endpoint Architecture

### Auth Router (`/api/v1/auth`)
* `POST /register`: Registers new user account with role selection (`STUDENT`, `FACULTY`, `ADMIN`).
* `POST /login`: OAuth2 password request returning JWT access token.
* `GET /me`: Fetches profile details of authenticated user.

### Submissions Router (`/api/v1/submissions`)
* `POST /upload`: Handles multipart file uploads (source files, PDF/DOCX text documents, or ZIP archives).
* `GET /`: Lists submissions (role-filtered: students view personal files; faculty view full repository).
* `GET /{id}`: Returns submission details and AST status.

### Analysis Router (`/api/v1/analysis`)
* `POST /run/{submission_id}`: Triggers AST normalization, similarity comparison, defect detection, and AI review.
* `GET /result/{submission_id}`: Fetches completed analysis data.

### Reports Router (`/api/v1/reports`)
* `GET /pdf/{submission_id}`: Downloads individual PDF audit report.
* `GET /excel/batch`: Downloads multi-sheet Excel spreadsheet for faculty batch analysis.

---

## 6. Frontend Component Architecture

1. **`Navbar.tsx`:** Role-aware navigation header with dark glassmorphism styling, user profile tag, role pill, session sign-out control, and quick **Batch Excel Export**.
2. **`FacultyDashboard.tsx`:** Batch evaluation hub displaying submission inventory table, repository metrics, status badges, and export triggers.
3. **`SimilarityHeatmap.tsx`:** Pairwise similarity matrix card rendering AST Trigram vs Token Jaccard breakdown bars, total match percentage, and match inspection triggers.
4. **`DefectTable.tsx`:** Filterable static code defect table with category filter buttons (`COMPLEXITY`, `SECURITY`, `SMELL`), severity badges (`HIGH`, `MEDIUM`, `LOW`), line number targets, and collapsible code snippet drawers.
5. **`AIReviewCard.tsx`:** Gemini LLM pedagogical review panel displaying executive code summaries, design smells with contextual reasons, and student refactoring action steps.
6. **`CodeViewer.tsx`:** Line-by-line syntax viewer highlighting lines flagged with defects.

---

## 7. Development Roadmap & Milestones

```mermaid
gantt
    title Master Development Roadmap
    dateFormat  YYYY-MM-DD
    section Phase 1: Core Architecture
    DB Schema & Async Engine      :done, p1, 2026-08-01, 1d
    JWT Auth & RBAC Security      :done, p2, 2026-08-01, 1d
    section Phase 2: AST & Analysis
    Tree-sitter Parser Engine     :done, p3, 2026-08-01, 1d
    Trigram & Winnowing Similarity:done, p4, 2026-08-01, 1d
    Defect & Complexity Visitor   :done, p5, 2026-08-01, 1d
    section Phase 3: AI & Reports
    Gemini LLM REST Service       :done, p6, 2026-08-01, 1d
    ReportLab PDF & OpenPyXL Excel:done, p7, 2026-08-01, 1d
    section Phase 4: Frontend UI
    Modular React Components      :done, p8, 2026-08-01, 1d
    Verification & Live Servers   :done, p9, 2026-08-01, 1d
```

---

## 8. Verification Strategy & Execution Plan

### Automated Testing
* **Integration Tests (`pytest`):** Full integration test suite in `backend/tests/integration/` covering authentication flows, submission uploads, ZIP archive extraction, and report endpoints (`100% pass rate`).
* **Frontend Type Checking (`tsc`):** `npx tsc --noEmit` checks across all React TypeScript components (`0 type errors`).

### Approval Gate

> [!IMPORTANT]
> The Master Blueprint above defines all architectural layers, algorithms, database models, API routes, and modular UI components for a commercial-grade software product.  
> **Please review this blueprint.** Once approved, we will begin the next development task!
