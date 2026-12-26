# Phase 4 — Code Quality & Defect Detection Engine Walkthrough

**Project Title:** AI-Powered Intelligent Source Code Analysis Platform  
**Developer:** Avaneesh Chandra Pawar (23BCT0070)  
**Status:** Phase 4 Quality & Defect Modules Completed & Verified

---

## 1. Phase 4 Quality & Defect Engines Implemented

### Module 1: Cognitive Complexity Engine ([cognitive_complexity.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/modules/quality/cognitive_complexity.py))
* `CognitiveComplexityEngine` calculates human cognitive load scores by analyzing nesting levels across conditional structures (`if`, `elif`, `switch`, `case`), loop structures (`for`, `while`, `do-while`), exception handlers (`try`, `catch`), and boolean binary operators (`and`, `or`, `&&`, `||`).

### Module 2: Maintainability Index Engine ([maintainability_index.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/modules/quality/maintainability_index.py))
* `MaintainabilityIndexEngine` calculates standardized 0-100 Maintainability Index scores based on Halstead Volume, Cyclomatic Complexity, LOC, and Comment Ratio. Classifies code quality into `EXCELLENT` ($\ge 80$), `GOOD` ($65-79$), `MODERATE` ($50-64$), and `POOR` ($< 50$).

### Module 3: AST Defect Visitor Engine ([defect_visitor.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/modules/quality/defect_visitor.py))
* `DefectVisitorEngine` performs multi-language AST scans detecting:
  - `DEEP_NESTED_LOOPS`: Loop nesting depth > 2.
  - `LONG_FUNCTION`: Function length > 50 lines.
  - `HIGH_CYCLOMATIC_COMPLEXITY`: Decision branches $\ge 5$.
  - `UNSAFE_EVAL_EXEC`: Dynamic code execution (`eval`, `exec`).
  - `UNSAFE_C_STRING_FN`: Unbounded memory buffer operations (`strcpy`, `strcat`, `gets`, `sprintf`).

### Module 4: Quality Auditor Service ([quality_service.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/modules/quality/quality_service.py))
* `CodeQualityAuditorService` orchestrates metrics calculations, cognitive complexity evaluation, maintainability index scoring, and defect scans for source files.

---

## 2. Database Changes ([models.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/infrastructure/db/models.py#L193))

Added `QualityAuditDB` table storing `maintainability_index`, `quality_grade`, `cognitive_complexity`, `defect_count`, `defect_items` JSON, and `quality_metrics` JSON.

---

## 3. Automated Test Verification Results

### Phase 4 Unit Suite (`pytest tests/unit/test_phase4_quality_engine.py`)
```text
============================= test session starts =============================
platform win32 -- Python 3.14.3, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\avane\OneDrive - vit.ac.in\Desktop\VIT\11-FALL SEM-2026-27\PROJECT\backend

tests\unit\test_phase4_quality_engine.py ....                            [100%]

============================== 4 passed in 0.70s ==============================
```

* **Full Backend Test Suite:** **20/20 passed** (`100% success rate`).
