# Phase 4 — Code Quality & Defect Detection Engine Blueprint

**Project Title:** AI-Powered Intelligent Source Code Analysis Platform  
**Target:** Phase 4 Code Quality, Cognitive Complexity & Security Auditor Engine  
**Developer:** Avaneesh Chandra Pawar (Reg. No: 23BCT0070)

---

## Executive Summary

Phase 4 expands the platform's code auditing capabilities by introducing three core quality engines:
1. **Cognitive Complexity Engine (`cognitive_complexity.py`):** Calculates human cognitive load scores by incrementing weight for nesting levels, conditional branches (`if`/`else`/`switch`), loops (`for`/`while`), exception handlers (`try`/`catch`), and recursive calls.
2. **Maintainability Index Engine (`maintainability_index.py`):** Calculates standardized 0-100 Maintainability Index scores based on Halstead Volume, Cyclomatic Complexity, Lines of Code (LOC), and Comment Ratio.
3. **AST Defect & Security Visitor Engine (`defect_visitor.py`):** Multi-language visitor detecting dangerous dynamic code execution (`eval`, `exec`), unsafe memory buffers (`strcpy`, `strcat`, `gets`, `sprintf`), deep loop nesting (>2), and long methods (>50 lines).

---

## 1. Modular Directory Structure (`backend/app/modules/quality/`)

```text
backend/app/modules/quality/
├── cognitive_complexity.py     # Cognitive complexity calculation engine
├── maintainability_index.py    # Standardized 0-100 Maintainability Index engine
├── defect_visitor.py           # Multi-language AST defect & security scanner
└── quality_service.py          # Orchestrator & DB persistence service
```

---

## 2. Maintainability Index Formula

$$\text{MI} = \max\left(0, \frac{171 - 5.2 \ln(V) - 0.23 \times G - 16.2 \ln(\text{LOC}) + 50 \sin(\sqrt{2.4 \times C})}{171} \times 100\right)$$

Where:
* $V$ = Estimated Halstead Volume
* $G$ = Cyclomatic Complexity
* $\text{LOC}$ = Lines of Code
* $C$ = Comment Ratio percentage

### Quality Classification Thresholds:
* **$\ge 80$:** `EXCELLENT` (Highly maintainable, clean code)
* **$65 - 79$:** `GOOD` (Acceptable maintainability)
* **$50 - 64$:** `MODERATE` (Maintainability smells present)
* **$< 50$:** `POOR` (High cognitive debt, refactoring required)

---

## 3. Database Table (`models.py`)

```mermaid
erDiagram
    QUALITY_AUDITS {
        string id PK
        string file_id FK
        float maintainability_index
        int cognitive_complexity
        string quality_grade
        json defect_items
        json quality_metrics
        datetime created_at
    }
```

---

## 4. Phase 4 REST API Endpoints

* `POST /api/quality/audit/{file_id}`: Triggers cognitive complexity, maintainability index, and defect audit for a file.
* `GET /api/quality/report/{file_id}`: Returns complete quality report including MI score, cognitive complexity, defect items, and refactoring recommendations.

---

### Approval Gate

> [!IMPORTANT]
> **Please review the Phase 4 Code Quality Blueprint above.**  
> Once approved, implementation of Phase 4 modules will begin immediately!
