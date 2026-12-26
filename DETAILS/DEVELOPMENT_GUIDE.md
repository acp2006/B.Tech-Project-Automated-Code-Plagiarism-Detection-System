# Technical Development Guide

This guide details the coding standards, architectural paradigms, testing conventions, and expansion workflows for developers contributing to the **AI-Powered Source Code Intelligence Platform**.

---

## 1. Architectural Boundaries (SOLID & Clean Architecture)

To ensure this platform remains testable and independent of external modules, developers must adhere to clean boundaries.

### 1.1 Modifying Domain Entities
*   **Location:** `backend/app/domain/models/models.py`
*   **Rule:** This file must contain only pure Python types and standard library constructs (like `@dataclass`).
*   **Violation:** Importing SQLAlchemy, Pydantic, or any third-party framework in the domain models is strictly forbidden.

### 1.2 Data Persistence Boundaries
*   **Location:** `backend/app/infrastructure/db/models.py` (SQLAlchemy schemas) and `backend/app/infrastructure/repositories/` (Concrete implementations).
*   **Rule:** Repository classes must implement the corresponding abstract base interface defined in `backend/app/domain/interfaces/repositories.py`.
*   **Workflow:**
    1.  Define the interface signature in `app/domain/interfaces/repositories.py`.
    2.  Write the SQLAlchemy schema in `app/infrastructure/db/models.py`.
    3.  Implement the concrete CRUD in `app/infrastructure/repositories/`.
    4.  Register and inject the dependency via `backend/app/api/dependencies.py`.

---

## 2. API Schema Validation Rules

All data entering the API gateway must be strictly typed and validated:
*   **Location:** `backend/app/api/schemas/`
*   **Rule:** Define a request validation schema (inherited from Pydantic `BaseModel`) and a separate response mapping schema.
*   **ORM Mapping:** Always configure `model_config = {"from_attributes": True}` in response schemas to allow SQLAlchemy objects to serialize directly into API responses.

---

## 3. Extending Parser Engines & Grammars

This system uses Tree-sitter for multi-language logic analysis.
To add support for a new language (e.g., Go, Rust):
1.  Add the official Tree-sitter language package (e.g., `tree-sitter-go`) to `backend/requirements.txt` and run `pip install`.
2.  Register the parser binding inside `backend/app/infrastructure/parser/core_parser.py`:
    ```python
    import tree_sitter_go
    LANGUAGES = {
        ...
        "go": Language(tree_sitter_go.language())
    }
    ```
3.  Add extension mapping inside `backend/app/core/constants.py`:
    ```python
    ALLOWED_EXTENSIONS = {
        ...
        "go": {".go"}
    }
    ```

---

## 4. Running the Test Suite

We use **PyTest** for testing. 
1.  Navigate to the `backend` folder:
    ```bash
    cd backend
    ```
2.  Run the test suite:
    ```bash
    pytest tests/
    ```

### Writing Test Cases:
*   **Unit Tests:** Place in `tests/unit/`. Mock database sessions and HTTP requests.
*   **Integration Tests:** Place in `tests/integration/`. Use SQLite memory-databases (`sqlite+aiosqlite:///:memory:`) to verify end-to-end API routes and schema validations.

---

## 5. Coding Standards & Code Conventions

*   **PEP 8 Compliance:** All code must pass PEP 8 style checking. Run formatting tools before checking in code:
    ```bash
    black app/
    flake8 app/
    ```
*   **Strict Docstrings:** Every public class, method, and function must include a docstring explaining its purpose, arguments, and return types.
*   **Semantic Logging:** Never use raw print statements (`print()`) for server tracing. Use the system logger:
    ```python
    import logging
    logger = logging.getLogger(__name__)
    
    logger.info("Executing logic scan...")
    logger.error("Processing failed: connection timeout.")
    ```
