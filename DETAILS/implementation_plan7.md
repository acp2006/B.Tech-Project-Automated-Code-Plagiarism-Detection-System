# Master Commercial SaaS Platform Blueprint v2.0

**Project Title:** AI-Powered Intelligent Source Code Analysis Platform  
**Target:** Commercial Production SaaS Platform (Enterprise Grade)  
**Developer:** Avaneesh Chandra Pawar (Reg. No: 23BCT0070)

---

## Executive Summary & Commercial Vision

The platform is transformed from a basic plagiarism checker into an **AI-Powered Source Code Intelligence Platform**. 

Instead of a simple "Upload $\rightarrow$ AST $\rightarrow$ Compare" flow, the system executes an end-to-end 10-stage processing pipeline:
$$\text{Upload} \rightarrow \text{Parse} \rightarrow \text{Analyze} \rightarrow \text{Compare} \rightarrow \text{AI Review} \rightarrow \text{Explain} \rightarrow \text{Visualize} \rightarrow \text{Report} \rightarrow \text{Analytics}$$

---

## 1. 10-Engine Decoupled Architecture

```mermaid
graph TD
    Client[React 18 Commercial SaaS Dashboard] --> APIGateway[API Gateway / FastAPI Router]
    APIGateway --> AuthEngine[1. Authentication Engine]
    APIGateway --> SubEngine[2. Submission Engine]
    SubEngine --> ParserEngine[3. Parser Engine - Tree-sitter]
    ParserEngine --> NormEngine[4. Normalization Engine]
    NormEngine --> SimEngine[5. Similarity Engine - 5-Dimensional]
    NormEngine --> QualEngine[6. Quality & Defect Engine]
    SimEngine --> AIEngine[7. AI Reasoning, Review & Chat Engine]
    QualEngine --> AIEngine
    AIEngine --> AnalyticsEngine[8. Smart Analytics Engine]
    AnalyticsEngine --> ReportEngine[9. Multi-Format Report Engine - PDF/Excel/CSV]
    ReportEngine --> Database[(10. DB Layer - SQLite/Postgres Ready)]
```

---

## 2. Platform Engine Specifications

### 1. Authentication Engine (`modules/auth/`)
* Bcrypt password hashing, JWT Access & Refresh tokens, RBAC roles (`ADMIN`, `FACULTY`, `STUDENT`).

### 2. Submission Engine (`modules/submission/`)
* Decompresses ZIP archives (`Assignment.zip`), parses student subdirectories (`Student_001/main.py`), and validates path safety.

### 3. Parser Engine (`modules/parser/`)
* Tree-sitter multi-language parser (`Python`, `Java`, `C`, `C++`, `JavaScript`, `C#`, `Go`) with UTF-8 byte offset slicing.

### 4. Normalization Engine (`modules/normalizer/`)
* Normalizes AST identifiers (`marks` $\rightarrow$ `VAR_1`) to eliminate variable renaming evasions.

### 5. Similarity Engine (`modules/similarity/`)
* 5-dimensional structural comparison ($40\%$ Node Topology, $20\%$ Functions, $20\%$ Control Flow, $10\%$ Call Graph, $10\%$ Complexity Delta).

### 6. Quality Engine (`modules/quality/`)
* Cognitive Complexity, Maintainability Index (0-100 score & grade), and AST Defect Visitor.

### 7. AI Reasoning, Review & Chat Engine (`modules/ai/`)
* **AI Reasoning Engine (`reasoning.py`):** Explains structural matches: *"Submission 14 and Submission 22 have a 92.3% structural similarity. Primary matching regions: Sorting Function, Binary Search, Control Flow. Identifiers renamed, execution flow nearly identical. Confidence: Very High. Recommendation: Manual review."*
* **AI Code Reviewer & Student Scorecard:** Quality 87/100, Maintainability 91%, Complexity Medium, Performance Good, Readability Excellent, Suggested Improvements.
* **AI Chat Assistant (`chat.py`):** Handles natural language queries from faculty (*"Why is Student 5 suspicious?"*).

### 8. Smart Analytics Engine (`modules/analytics/`)
* Computes system-wide metrics: Total Assignments (48), Students (286), Files Processed (1124), Comparisons (87,520), Average Similarity (18%), Critical Issues (32), High Risk Cases (4).
* Computes Smart Analytics: Most copied assignment, Average complexity, Most common defects, Most duplicated functions.

### 9. Multi-Format Report Engine (`modules/reports/`)
* ReportLab PDF Audit Reports, OpenPyXL Multi-Sheet Excel Reports (*Submissions Summary*, *Plagiarism Matrix*, *Defects Log*), and CSV exports.

### 10. Database Layer (`infrastructure/db/`)
* SQLAlchemy ORM with timezone-aware UTC datetime defaults.

---

## 3. Advanced Visualizations & Components UI Hierarchy

1. **`SimilarityNetwork.tsx`:** Graph visualization illustrating copy relationships (`Student A` $\rightarrow$ `Student B` $\rightarrow$ `Student C`).
2. **`ASTViewer.tsx`:** Interactive tree viewer allowing faculty to visually inspect matching AST nodes.
3. **`AnalyticsMetrics.tsx`:** Overview stats cards for system-wide assignment and risk counts.
4. **`AIChatDrawer.tsx`:** Interactive AI chat drawer for faculty queries.
5. **`Navbar.tsx` & `Sidebar.tsx`:** Commercial SaaS layout with navigation drawers.

---

## 4. Phase 5 & 6 API Route Map

* `GET /api/v1/analytics/dashboard`: System-wide metrics (Assignments, Students, Files, Risk Cases).
* `POST /api/v1/ai/reason`: Generate AI reasoning explanation for a similarity match pair.
* `POST /api/v1/ai/chat`: Query AI assistant about suspicious submissions.
* `GET /api/v1/reports/csv/batch`: Download batch audit log in CSV format.

---

### Approval Gate

> [!IMPORTANT]
> **Please review the Commercial SaaS Platform Blueprint v2.0 above.**  
> Once approved, implementation of the AI Reasoning Engine, Analytics Engine, AI Chat Assistant, and Advanced Visualizations will begin immediately!
