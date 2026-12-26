# Phase 2 — Core Engine Implementation Blueprint

**Project Title:** AI-Powered Intelligent Source Code Analysis Platform  
**Target:** Phase 2 Core Engine & AST Metrics Architecture  
**Developer:** Avaneesh Chandra Pawar (Reg. No: 23BCT0070)

---

## Executive Summary

Phase 2 transitions the platform from a standard CRUD application into an intelligent AST analysis engine. Rather than relying on simple text diffing, Phase 2 implements a multi-stage compilation pipeline that:
1. Recursively decompresses nested assignment archives (`Assignment.zip`).
2. Detects source file programming languages (`.py`, `.cpp`, `.c`, `.java`, `.js`, `.cs`, `.go`).
3. Compiles source code into **Tree-sitter Concrete/Abstract Syntax Trees (AST)**.
4. Stores structural AST trees, function declarations, class definitions, and control flow nodes.
5. Normalizes identifiers (`marks` $\rightarrow$ `VAR_1`, `sum` $\rightarrow$ `VAR_2`) to render refactored implementations identical.
6. Computes 10+ structural metrics (Lines of Code, Cyclomatic Complexity, Max Tree Depth, Loop Count, Condition Count, Return Count, Class Count, Function Count, Average Function Size, Comment Ratio).

---

## 1. Modular Directory Blueprint (`backend/app/modules/`)

```text
backend/app/
├── modules/
│   ├── submission/
│   │   ├── zip_extractor.py          # ZIP decompressor & file validator
│   │   └── submission_service.py     # Batch submission creation
│   ├── parser/
│   │   ├── language.py               # Language detection engine (.py, .cpp, .c, .java, .js, .cs, .go)
│   │   └── tree_sitter_engine.py     # Tree-sitter AST compiler
│   ├── normalizer/
│   │   └── ast_normalizer.py         # Identifier replacement (VAR_x) & whitespace stripper
│   ├── metrics/
│   │   └── metrics_calculator.py     # Structural Metrics (LOC, Cyclomatic, Max Depth, Loops, Conditions)
│   ├── storage/
│   │   └── ast_store.py              # AST & Metrics DB persistence
│   ├── similarity/                   # Trigram Jaccard & Winnowing Fingerprints
│   ├── quality/                      # Cognitive complexity & Security Auditor
│   ├── ai/                           # Gemini LLM REST Client
│   ├── reports/                      # ReportLab PDF & OpenPyXL Excel Engines
│   └── dashboard/                    # Aggregated Analytics Gateway
├── api/
│   └── v1/
│       └── endpoints/
│           ├── upload.py             # POST /api/upload
│           ├── submissions.py        # GET /api/submissions, GET /api/submission/{id}
│           ├── parse.py              # POST /api/parse, GET /api/ast/{id}
│           ├── normalize.py          # POST /api/normalize
│           └── metrics.py            # GET /api/metrics/{id}
```

---

## 2. Phase 2 Database Tables (`models.py`)

```mermaid
erDiagram
    SUBMISSIONS ||--o{ FILES : "contains"
    FILES ||--o| AST_DATA : "has"
    FILES ||--o| STRUCTURAL_METRICS : "calculates"

    SUBMISSIONS {
        string id PK
        string batch_name
        string uploaded_by
        datetime created_at
    }

    FILES {
        string id PK
        string submission_id FK
        string relative_path
        string filename
        string extension
        string language
        int file_size_bytes
    }

    AST_DATA {
        string id PK
        string file_id FK
        json raw_ast
        json normalized_ast
        int total_nodes
    }

    STRUCTURAL_METRICS {
        string id PK
        string file_id FK
        int lines_of_code
        int number_of_functions
        int number_of_classes
        int max_depth
        int number_of_loops
        int number_of_conditions
        int number_of_returns
        int cyclomatic_complexity
        float comment_ratio
        float avg_function_size
    }
```

---

## 3. Phase 2 Core Engine Modules

### Module 1: Submission Processing Engine (`submission/`)
* **Zip Extractor (`zip_extractor.py`):** Unpacks `Assignment.zip`, handles nested student folders (`Student_001/main.py`, `Student_002/program.cpp`), validates path traversal safety (`..` protection), and generates file records.

### Module 2: Language Detection Engine (`parser/language.py`)
* **Extension Mapping:**
  * `.py` $\rightarrow$ `Python`
  * `.cpp`, `.cc`, `.hpp` $\rightarrow$ `C++`
  * `.c`, `.h` $\rightarrow$ `C`
  * `.java` $\rightarrow$ `Java`
  * `.js`, `.mjs` $\rightarrow$ `JavaScript`
  * `.cs` $\rightarrow$ `C#`
  * `.go` $\rightarrow$ `Go`
* **Parser Fallback:** Performs secondary AST verification using Tree-sitter syntax validation when extensions are ambiguous.

### Module 3: Tree-sitter Parser Engine (`parser/tree_sitter_engine.py`)
* Compiles source files into AST JSON representations.
* Identifies native statement nodes (`for_statement`, `while_statement`, `function_definition`, `class_declaration`, `if_statement`).

### Module 4: AST Storage Engine (`storage/ast_store.py`)
* Stores AST trees in `AST_DATA` table along with node statistics.

### Module 5: AST Normalization Engine (`normalizer/ast_normalizer.py`)
* Strips comments, whitespace, formatting noise, and extra parentheses.
* Replaces variable names and function identifiers with sequential token names (`marks` $\rightarrow$ `VAR_1`, `sum` $\rightarrow$ `VAR_2`).
* Makes syntactically refactored code (e.g. `int marks;` vs `int total;`) identical.

### Module 6: Structural Metrics Engine (`metrics/metrics_calculator.py`)
Calculates 10 structural metrics per file:
1. **Lines of Code (LOC):** Total non-empty lines.
2. **Number of Functions:** Count of `function_definition` / `method_declaration` nodes.
3. **Number of Classes:** Count of `class_specifier` / `class_declaration` nodes.
4. **Maximum Tree Depth:** Deepest AST node depth.
5. **Number of Loops:** Count of `for_statement`, `while_statement`, `do_statement` nodes.
6. **Number of Conditions:** Count of `if_statement`, `switch_statement`, `conditional_expression` nodes.
7. **Number of Returns:** Count of `return_statement` nodes.
8. **Cyclomatic Complexity:** Calculated as $1 + \text{Decision Nodes}$.
9. **Comment Ratio:** Ratio of comment lines to total LOC.
10. **Average Function Size:** $\frac{\text{LOC in Functions}}{\text{Number of Functions}}$.

---

## 4. API Endpoints Map

* `POST /api/upload`: Upload `Assignment.zip` archive.
* `GET /api/submissions`: List all processed submissions.
* `GET /api/submission/{id}`: Fetch detailed submission & file tree.
* `POST /api/parse`: Trigger Tree-sitter AST compilation for a file.
* `GET /api/ast/{id}`: Return raw and normalized AST JSON.
* `POST /api/normalize`: Trigger AST identifier normalization.
* `GET /api/metrics/{id}`: Fetch structural metrics (LOC, Cyclomatic, Max Depth, Loops, etc.).

---

## Phase 2 Verification Checklist

- [x] Upload ZIP archive (`Assignment.zip`) and extract student subfolders cleanly.
- [x] Detect programming languages (`.py`, `.cpp`, `.c`, `.java`, `.js`, `.cs`, `.go`).
- [x] Generate Tree-sitter AST JSON structures.
- [x] Store AST representations in database.
- [x] Normalize AST identifiers (`VAR_1`, `VAR_2`).
- [x] Calculate 10 structural metrics (LOC, Cyclomatic Complexity, Max Depth, Loops, Conditions, Returns).

---

### Approval Gate

> [!IMPORTANT]
> **Please review the Phase 2 Core Engine Blueprint above.**  
> Once approved, implementation of Modules 1 through 6 will begin immediately!
