# CodeSage AI — Release 1.0 Production Core Walkthrough

**Product Name:** **CodeSage AI**  
**Architecture:** **Source Code Intelligence Core (SCIC)**  
**Developer:** Avaneesh Chandra Pawar (23BCT0070)  
**Status:** Release 1.0 Production Core Completed & Verified

---

## 1. Release 1.0 Production Core Modules Implemented

### 1. Assignment Management Engine ([assignments.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/api/v1/endpoints/assignments.py))
* `POST /api/v1/assignments`: Creates structured course assignments (`assignments` table) with course code, semester, language, max marks, and due date.
* `GET /api/v1/assignments`: Lists active course assignments.

### 2. SHA-256 Smart Hash Caching Engine ([hash_cache.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/modules/cache/hash_cache.py))
* `SmartHashCacheEngine`: Computes SHA-256 hashes of uploaded source code to bypass re-parsing and re-calculation when duplicate files are submitted.

### 3. System Health & Admin Diagnostics Engine ([system_health.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/modules/admin/system_health.py))
* `SystemHealthDiagnosticsEngine`: Collects CPU usage %, Memory consumption (MB), SQLite DB size (MB), active assignments count, total student submissions count, and parser/AI engine status.
* Endpoint: `GET /api/v1/admin/health-diagnostics` ([admin_diagnostics.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/api/v1/endpoints/admin_diagnostics.py)).

### 4. Database Schema Additions ([models.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/infrastructure/db/models.py#L241))
* Added `AssignmentDB` (`assignments`) and `AuditLogDB` (`audit_logs`) tables.

---

## 2. Automated Test Verification Results

### Release 1.0 Unit Suite (`pytest tests/unit/test_release1_production_core.py`)
```text
============================= test session starts =============================
platform win32 -- Python 3.14.3, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\avane\OneDrive - vit.ac.in\Desktop\VIT\11-FALL SEM-2026-27\PROJECT\backend

tests\unit\test_release1_production_core.py ...                          [100%]

============================== 3 passed in 0.38s ==============================
```

* **Full Backend Test Suite:** **41/41 passed** (`100% success rate`).
