# Comprehensive Project Plan & Architectural Blueprint

**Project Title:** AI-Powered Intelligent Source Code Analysis Platform for Plagiarism Detection, Structural Defect Analysis, and Automated Code Review  
**Developer:** Avaneesh Chandra Pawar (Reg. No: 23BCT0070) — Final Year B.Tech Capstone  
**Target Completion:** 7-Day Intensive Development Sprint  
**Target Quality:** Production-Grade Clean Architecture (NOT a demo / prototype)

---

## Executive Summary & System Goals

The **AI-Powered Intelligent Source Code Analysis Platform** is an enterprise-grade academic code auditing platform designed to automate code plagiarism detection, structural code smell identification, AST-driven defect analysis, and AI-assisted feedback for faculty and students.

Unlike basic text-based diff or fingerprint tools that fail against trivial refactoring (e.g., variable renaming, dead code insertion, statement reordering), this platform parses source files into **Concrete / Abstract Syntax Trees (AST)** using **Tree-sitter**. It normalizes identifiers, computes **AST Trigram Jaccard Indexing & Winnowing Fingerprints**, detects structural anti-patterns (nested loop depth, high cognitive complexity, long methods, unsafe memory operations), and leverages **Google Gemini API** for pedagogical code reviews and refactoring suggestions.

---

## User Review Required

> [!IMPORTANT]
> **Strict Constraints Acknowledged:**
> 1. **No Unnecessary External Software:** Built strictly using Python 3.10+, React (Vite + TypeScript), FastAPI, SQLite (async ORM via SQLAlchemy + Alembic), Tree-sitter, Tailwind CSS, Recharts, and Google Gemini REST API.
> 2. **No Code Generation Yet:** Execution will start ONLY after this plan is reviewed and explicitly approved by you.
> 3. **Step-by-Step Delivery:** Every component will be built modularly following Clean Architecture principles (API, Services, Domain Models, Infrastructure Repositories, Frontend Components).

---

## 1. Clean Architecture & System Architecture

```mermaid
graph TD
    subgraph Frontend Layer [React 18 + TypeScript + Tailwind CSS]
        UI[Dashboard / Upload Portal / Results Viewer]
        Charts[Recharts Heatmaps & Complexity Graphs]
        APIClient[Axios / Fetch API Client + Auth Interceptor]
    end

    subgraph API & Gateway Layer [FastAPI REST API]
        Router[FastAPI APIRouter]
        AuthGuard[JWT Auth & RBAC Middleware]
        Schemas[Pydantic V2 Request / Response Schemas]
    end

    subgraph Service Layer [Core Domain Logic]
        ParsingSvc[Parsing & AST Extraction Service]
        SimSvc[AST Trigram & Token Winnowing Similarity Engine]
        DefectSvc[AST Visitor Pattern Defect & Complexity Engine]
        AISvc[Gemini LLM Prompting & Schema Validator Service]
        ReportSvc[ReportLab PDF & OpenPyXL Excel Export Engine]
    end

    subgraph Infrastructure Layer [Data & Third-Party]
        TreeSitter[Tree-sitter Parser Engine (C, C++, Java, Py, JS)]
        SQLAlchemy[Async SQLAlchemy ORM]
        SQLite[(SQLite DB / Postgres Ready)]
        GeminiAPI[Google Gemini REST API Engine]
    end

    UI --> APIClient
    APIClient --> Router
    Router --> AuthGuard
    AuthGuard --> Schemas
    Schemas --> Service Layer
    ParsingSvc --> TreeSitter
    SimSvc --> ParsingSvc
    DefectSvc --> ParsingSvc
    AISvc --> GeminiAPI
    ReportSvc --> Service Layer
    Service Layer --> SQLAlchemy
    SQLAlchemy --> SQLite
```

---

## 2. Directory Structure

```text
PROJECT/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   ├── v1/
│   │   │   │   ├── endpoints/
│   │   │   │   │   ├── auth.py           # JWT Authentication & RBAC
│   │   │   │   │   ├── submissions.py    # File & Archive Upload / Status
│   │   │   │   │   ├── analysis.py       # Plagiarism, Defect & AI execution
│   │   │   │   │   ├── reports.py        # PDF & Excel Export triggers
│   │   │   │   │   └── health.py         # System liveness & DB diagnostics
│   │   │   │   └── api_router.py         # Aggregated V1 API Router
│   │   │   ├── dependencies.py           # DB session & auth injection
│   │   │   └── schemas/                  # Pydantic Request/Response models
│   │   │       ├── auth.py
│   │   │       ├── submission.py
│   │   │       └── report.py
│   │   ├── core/
│   │   │   ├── config.py                 # Pydantic Settings & Env vars
│   │   │   ├── security.py               # Bcrypt password hashing & JWT tokens
│   │   │   └── exceptions.py             # Custom HTTP Exception Handlers
│   │   ├── domain/                       # Pure Domain Entities & Interfaces
│   │   │   └── models/
│   │   │       └── models.py
│   │   ├── infrastructure/
│   │   │   ├── db/
│   │   │   │   ├── connection.py         # Async engine & sessionmaker
│   │   │   │   └── models.py             # SQLAlchemy DB Tables
│   │   │   ├── parser/
│   │   │   │   └── core_parser.py        # Multi-language Tree-sitter wrappers
│   │   │   └── repositories/             # Data Access Object Repositories
│   │   │       ├── user_repository.py
│   │   │       ├── submission_repository.py
│   │   │       ├── similarity_repository.py
│   │   │       ├── defect_repository.py
│   │   │       └── ai_repository.py
│   │   └── services/                     # Business Logic Layer
│   │       ├── parsing.py                # AST flattening & Identifier normalization
│   │       ├── similarity.py             # Trigram Jaccard & Winnowing Fingerprints
│   │       ├── defect.py                 # Cognitive Complexity & Security Visitor
│   │       ├── ai.py                     # Gemini API REST integration & JSON validation
│   │       ├── reporting.py              # ReportLab PDF & OpenPyXL Excel generation
│   │       └── upload.py                 # ZIP extraction & file sandbox management
│   │   └── main.py                       # FastAPI application entry point
│   ├── tests/
│   │   ├── conftest.py                   # Pytest fixtures & async test client
│   │   ├── unit/                         # AST & similarity metric unit tests
│   │   └── integration/                  # API endpoint integration tests
│   ├── uploads/                          # Local file storage sandbox
│   ├── .env.example
│   ├── pytest.ini
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── assets/                       # Branding logos & static assets
│   │   ├── components/                   # Modular Reusable UI Components
│   │   │   ├── Navbar.tsx                # Role-aware Navigation Bar
│   │   │   ├── Sidebar.tsx               # Dashboard Navigation Drawer
│   │   │   ├── SimilarityHeatmap.tsx     # Plagiarism Heatmap Grid
│   │   │   ├── DefectTable.tsx           # Categorized Defect & Smell List
│   │   │   ├── CodeViewer.tsx            # Line-by-line syntax highlight & diff
│   │   │   └── AIReviewCard.tsx          # Gemini Pedagogical Suggestions
│   │   ├── pages/                        # Page-level Routing views
│   │   │   ├── LandingPage.tsx           # Product overview & feature highlights
│   │   │   ├── LoginPage.tsx             # Auth Portal (Student/Faculty)
│   │   │   ├── StudentDashboard.tsx      # Submission & personal review tab
│   │   │   ├── FacultyDashboard.tsx      # Batch analytics & batch similarity heatmaps
│   │   │   └── AnalysisDetail.tsx        # Comprehensive report view
│   │   ├── services/
│   │   │   └── api.ts                    # Axios / Fetch client API methods & types
│   │   ├── App.tsx                       # React SPA Router & Auth State
│   │   ├── index.css                     # Tailwind CSS design tokens & glows
│   │   └── main.tsx                      # DOM root mount
│   ├── index.html
│   ├── package.json
│   ├── tailwind.config.js
│   └── vite.config.ts
├── README.md                             # Comprehensive technical documentation
└── DEVELOPMENT_GUIDE.md                  # Quickstart guide for execution
```

---

## 3. Core Modules & Technical Specifications

| Module Name | Component / Engine | Functionality Description |
| :--- | :--- | :--- |
| **AST Parser** | Tree-sitter | Parses C, C++, Java, Python, and JavaScript into Concrete Syntax Trees. Converts native ASTs into normalized JSON structures. |
| **Identifier Normalizer** | Parsing Service | Strips comments/formatting and replaces user variable/function names with sequential tokens (`VAR_0`, `FUNC_1`) to neutralize variable renaming evasions. |
| **Similarity Engine** | Similarity Service | Computes $O(N)$ Trigram Jaccard similarity over node types & normalized token streams. Calculates overall weighted similarity. |
| **Defect Auditor** | Defect Service | Implements AST visitor rules for: (1) Deep loop nesting depth (>2), (2) Long methods (>50 lines), (3) Unsafe functions (`eval`, `strcpy`, `exec`). |
| **AI Pedagogical Engine** | Gemini REST API | Constructs structured prompts and parses strict JSON responses for code summaries, design smells, and student refactoring actions. |
| **Reporting Engine** | ReportLab + OpenPyXL | Renders print-ready PDF audit reports and exportable Excel spreadsheets containing batch plagiarism matrices and defect breakdowns. |
| **RBAC Security** | JWT + FastAPI Middleware | Enforces Role-Based Access Control (`ADMIN`, `FACULTY`, `STUDENT`) to govern upload, review, and report download rights. |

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

## 5. API Endpoint Directory

### Authentication (`/api/v1/auth`)
* `POST /register`: Create student or faculty account.
* `POST /login`: OAuth2 password flow returning JWT access token.
* `GET /me`: Get authenticated user profile.

### Submissions (`/api/v1/submissions`)
* `POST /upload`: Upload single source code file, text/doc, or ZIP archive.
* `GET /`: List submissions (filtered by role).
* `GET /{id}`: Retrieve submission metadata and parsing status.

### Analysis & Audit (`/api/v1/analysis`)
* `POST /run/{submission_id}`: Trigger AST parsing, similarity matching, defect analysis, and Gemini AI review.
* `GET /result/{submission_id}`: Fetch aggregated analysis results (similarities, defects, AI review).

### Reports & Export (`/api/v1/reports`)
* `GET /pdf/{submission_id}`: Download audit report as a PDF document.
* `GET /excel/batch`: Download batch plagiarism matrix and defects breakdown as an Excel spreadsheet.

---

## 6. Frontend Pages & UI Component Hierarchy

1. **Landing Page (`/`):**
   * Dark theme with glassmorphism, floating code blocks, feature breakdown, architecture overview.
   * Call to action to login / register.

2. **Auth Portal (`/login`):**
   * Tabbed toggle between **Login** and **Registration**.
   * Role selection (`STUDENT` vs `FACULTY`).

3. **Student Dashboard (`/dashboard`):**
   * Drag-and-drop file upload zone (accepts `.py`, `.java`, `.c`, `.cpp`, `.js`, `.zip`).
   * Submission history table with status badges (`PENDING`, `COMPLETED`).
   * Quick-view results modal for personal defect reports and refactoring tips.

4. **Faculty Audit Dashboard (`/faculty`):**
   * Batch assignment analytics overview.
   * Cross-submission similarity matrix / heatmap table.
   * Defect severity distribution graphs (Recharts).
   * One-click PDF & Excel report export buttons.

5. **Detailed Analysis Viewer (`/analysis/:id`):**
   * **Side-by-Side Code Viewer:** Displays code with highlighted defect lines and matching plagiarized blocks.
   * **Defect & Code Smell Summary Table:** Filterable by Severity (`HIGH`, `MEDIUM`, `LOW`) and Category (`SECURITY`, `COMPLEXITY`, `SMELL`).
   * **AI Review Card:** Gemini summary, identified design smells, and student action items.

---

## 7. 7-Day Intensive Development Sprint Schedule

| Day | Focus Phase | Key Deliverables |
| :---: | :--- | :--- |
| **Day 1** | **Architecture & Foundation Setup** | Finalize DB schemas, setup async SQLAlchemy engine, configure Pydantic V2 settings, initialize JWT auth. |
| **Day 2** | **Tree-sitter Parser & Normalization Engine** | Multi-language Tree-sitter parsers (Py, Java, C, C++, JS), identifier replacement (`VAR_x`), AST JSON serializer. |
| **Day 3** | **Similarity & Defect Analysis Engine** | AST Trigram Jaccard calculation, Token Winnowing algorithm, Cognitive complexity visitor, Security smell detector. |
| **Day 4** | **AI Integration & Report Generation** | Gemini REST API integration with JSON fallback, ReportLab PDF layout builder, OpenPyXL Excel generator. |
| **Day 5** | **Frontend Core & State Management** | React SPA router, auth context, dark theme glassmorphism design system, File upload dropzone. |
| **Day 6** | **Frontend Visualizations & Analytics** | Plagiarism heatmap grids, Recharts defect breakdown, side-by-side code visualizer, Report download UI. |
| **Day 7** | **Integration, E2E Testing & Polishing** | End-to-end integration tests, error boundary polish, documentation finalization, faculty demo preparation. |

---

## 8. Risk Management & Future Scope

### Technical Risks & Mitigations
* **Risk 1: Tree-sitter Native Library Compilation across OS platforms.**
  * *Mitigation:* Use official `tree-sitter-language` PyPI pre-built wheels (`tree-sitter-python`, `tree-sitter-c`, etc.) to eliminate C compiler dependencies.
* **Risk 2: Multi-byte UTF-8 string slicing in Python vs byte offsets.**
  * *Mitigation:* Explicitly slice `source_code.encode('utf-8')[start_byte:end_byte].decode('utf-8')` as implemented in parser core.
* **Risk 3: Gemini API rate limits or quota exhaustion.**
  * *Mitigation:* Graceful offline fallback mode returning static analysis summaries whenever Gemini key is unconfigured or rate-limited.

### Future Scope
* **Support for additional languages:** C#, Go, Rust, Ruby.
* **Git Repository Webhooks:** Automatic pull request plagiarism and defect auditing for GitHub/GitLab.
* **Vector Database Integration:** Embedding-based semantic code search using FAISS or Qdrant for semantic similarity beyond ASTs.

---

## Verification & Execution Plan

### Automated Testing
* **Unit Tests (`pytest`):** Test AST parser normalization, Jaccard math, defect rules, and report generation in isolation.
* **Integration Tests:** Execute full async API flows for registration, file upload, AST comparison, and PDF exports.
* **Frontend Type Checking:** `npx tsc --noEmit` and Vite production build checks.

---

### Approval Gate

> [!IMPORTANT]
> The plan above covers all requirements, architecture layers, schemas, APIs, and sprint tasks.  
> **Please review this document.** Once you approve this plan, I will wait for your command to begin Step 1 of implementation.
