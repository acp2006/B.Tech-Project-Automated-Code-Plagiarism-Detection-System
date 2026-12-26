# Phase 2 — Core Engine Implementation Walkthrough

**Project Title:** AI-Powered Intelligent Source Code Analysis Platform  
**Developer:** Avaneesh Chandra Pawar (23BCT0070)  
**Status:** Phase 2 Core Modules Completed & Verified

---

## 1. Phase 2 Core Engine Modules Implemented

### Module 1: Submission Processing Engine ([zip_extractor.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/modules/submission/zip_extractor.py))
* `ZipExtractorEngine` decompresses student assignment archives (`Assignment.zip`), handles nested student subfolders (`Student_001/main.py`, `Student_002/program.cpp`), enforces path traversal protection, and builds submission inventories.

### Module 2: Language Detection Engine ([language.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/modules/parser/language.py))
* `LanguageDetector` performs fast, deterministic language classification supporting:
  * `.py` $\rightarrow$ `Python`
  * `.cpp`, `.cc`, `.cxx`, `.hpp` $\rightarrow$ `C++`
  * `.c`, `.h` $\rightarrow$ `C`
  * `.java` $\rightarrow$ `Java`
  * `.js`, `.mjs` $\rightarrow$ `JavaScript`
  * `.cs` $\rightarrow$ `C#`
  * `.go` $\rightarrow$ `Go`

### Module 3: Tree-sitter Parser Engine ([tree_sitter_engine.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/modules/parser/tree_sitter_engine.py))
* `TreeSitterParserEngine` compiles source code into preorder AST JSON dictionaries, supporting Python, C, C++, Java, and JavaScript with UTF-8 byte offset slicing.

### Module 4: AST Storage Database Tables ([models.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/infrastructure/db/models.py#L125-L170))
* Added `FileDB`, `ASTDataDB`, and `StructuralMetricsDB` database tables for persistent storage of raw/normalized ASTs and metrics.

### Module 5: AST Normalization Engine ([ast_normalizer.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/modules/normalizer/ast_normalizer.py))
* `ASTNormalizerEngine` strips comments, whitespace, formatting, and replaces variable/identifier names with positional tokens (`marks` $\rightarrow$ `VAR_1`, `sum` $\rightarrow$ `VAR_2`), neutralizing variable renaming evasions.

### Module 6: Structural Metrics Engine ([metrics_calculator.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/modules/metrics/metrics_calculator.py))
* `StructuralMetricsEngine` computes 10 metrics:
  1. *Lines of Code (LOC)*
  2. *Number of Functions*
  3. *Number of Classes*
  4. *Maximum AST Tree Depth*
  5. *Number of Loops*
  6. *Number of Conditions*
  7. *Number of Returns*
  8. *Cyclomatic Complexity* ($1 + \text{Decision Nodes}$)
  9. *Comment Ratio*
  10. *Average Function Size*

---

## 2. Automated Test Verification Results

### Unit Tests (`pytest tests/unit/test_phase2_core_engine.py`)
```text
============================= test session starts =============================
platform win32 -- Python 3.14.3, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\avane\OneDrive - vit.ac.in\Desktop\VIT\11-FALL SEM-2026-27\PROJECT\backend

tests\unit\test_phase2_core_engine.py ....                               [100%]

============================== 4 passed in 0.40s ==============================
```

---

## Phase 2 Verification Checklist
- [x] **Module 1:** Upload ZIP & extract student subdirectories.
- [x] **Module 2:** Language detection (.py, .cpp, .c, .java, .js, .cs, .go).
- [x] **Module 3:** Tree-sitter AST JSON compiler.
- [x] **Module 4:** AST & Structural Metrics DB persistence tables.
- [x] **Module 5:** Identifier normalization (`VAR_1`, `VAR_2`).
- [x] **Module 6:** 10 structural metrics calculator.
