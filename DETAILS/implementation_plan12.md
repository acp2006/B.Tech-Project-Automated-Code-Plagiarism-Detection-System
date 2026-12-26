# CodeSage AI — Master Commercial Product Specification Blueprint

**Product Name:** **CodeSage AI**  
**Tagline:** *"Beyond Plagiarism. Understand Every Line of Code."*  
**Developer:** Avaneesh Chandra Pawar (Reg. No: 23BCT0070)  
**Target:** Enterprise Commercial Code Intelligence & Academic Audit SaaS Platform

---

## Executive Summary & Rebranding Vision

**CodeSage AI** transforms source code analysis from simple percentage diffing into a full-scale **Source Code Intelligence & Pedagogical Audit Platform**.

Instead of returning raw similarity percentages, CodeSage AI generates:
1. **Student Code Quality Scorecard (0-100 Rating):** Readability, Maintainability, Complexity, Performance, Security, and Best Practices with actionable AI refactoring tips.
2. **Faculty Risk & Evidence Report:** Multidimensional risk assessment (`Low`, `Medium`, `High`, `Critical`) combining similarity, AST evidence, complexity delta, and algorithm metadata.
3. **Natural Language AI Explanation Engine:** Plain-language reasoning explaining why student submissions share structural similarity despite variable renaming or comment changes.
4. **Interactive AI Assistant (CodeSage Chat):** Enables instructors to ask natural language questions (*"Why is Student 22 marked High Risk?"*).
5. **Multi-Format Enterprise Exports:** Student PDF Reports, Faculty PDF Audits, Assignment Summaries, Multi-sheet Excel Workbooks, and CSV logs.

---

## 1. Dedicated AI Service Architecture Pipeline

```mermaid
graph TD
    Client[CodeSage AI React Dashboard] --> API[FastAPI API Gateway]
    API --> AIService[Dedicated AI Service Pipeline]
    
    AIService --> PromptBuilder[Context-Aware Prompt Builder]
    PromptBuilder --> GeminiAPI[Google Gemini API gemini-1.5-flash]
    GeminiAPI --> Validator[JSON Response Validator & Formatter]
    Validator --> DB[(Database - AIExplanationDB)]
    DB --> Client
```

---

## 2. CodeSage AI Scorecard Engines

### 1. Student Code Quality Scorecard (`modules/quality/`)
* **Overall Quality Rating:** 0–100 calculated from Maintainability Index, Cognitive Complexity, and Defect Density.
* **Component Metrics:**
  * *Maintainability:* 0–100 score
  * *Readability:* Comment density & identifier naming grade
  * *Complexity:* `Low`, `Medium`, `High`
  * *Performance:* Estimated Time ($O(1), O(N), O(N^2)$) & Space Complexity
  * *Security:* Unsafe function scan results (`eval`, `exec`, `strcpy`)
  * *Best Practices:* % compliance
* **AI Student Feedback:** Plain-language summary explaining how to improve function decomposition and reduce nesting depth.

### 2. Faculty Management-Level View & Risk Engine (`modules/dashboard/` & `modules/hise/`)
* **Enterprise Management Metrics:** Assignments (10), Students (286), Files (1,148), Avg Similarity (14%), Critical Cases (4), High Risk (11), Avg Quality (84%).
* **Multi-Factor Risk Engine:**
  $$\text{Risk} = f(\text{HISE Similarity}, \text{Matched Evidence Count}, \text{Complexity Delta}, \text{Algorithm Metadata})$$
  * Classification: `Low`, `Medium`, `High`, `Critical`.

---

## 3. Rebranding Updates Across Codebase

### 1. Frontend ([App.tsx](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/frontend/src/App.tsx), [Navbar.tsx](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/frontend/src/components/Navbar.tsx))
* Rebrand application title to **CodeSage AI**.
* Add Tagline: *"Beyond Plagiarism. Understand Every Line of Code."*
* Update header branding, icons, and hero sections.

### 2. PDF & Excel Exports ([pdf_generator.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/modules/reports/pdf_generator.py), [excel_generator.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/modules/reports/excel_generator.py))
* Header branding: *"CodeSage AI — Source Code Intelligence Audit Report"*.

### 3. Backend API Root ([main.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/main.py))
* OpenAPI Title: `"CodeSage AI - Source Code Intelligence Platform"`.

---

## 4. Phase 7 REST API Route Map

* `GET /api/v1/dashboard/student-scorecard/{submission_id}`: Retrieves detailed Student Code Quality Scorecard.
* `GET /api/v1/reports/pdf/student/{submission_id}`: Downloads individual Student PDF Report.
* `GET /api/v1/reports/pdf/faculty/{submission_id}`: Downloads Faculty Audit PDF Report.

---

### Approval Gate

> [!IMPORTANT]
> **Please review the CodeSage AI Master Product Specification Blueprint above.**  
> Once approved, rebranding across frontend/backend, Student/Faculty Scorecard engines, and multi-format report updates will begin immediately!
