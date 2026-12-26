# Phase 7 — Executive Dashboard & High-Risk Queue Engine Walkthrough

**Project Title:** AI-Powered Intelligent Source Code Analysis Platform  
**Developer:** Avaneesh Chandra Pawar (23BCT0070)  
**Status:** Executive Dashboard & High-Risk Case Queue Engine Completed & Verified

---

## 1. Executive Dashboard Modules Implemented

### Module 1: High-Risk Case Queue Manager ([high_risk_queue.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/modules/dashboard/high_risk_queue.py))
* `HighRiskQueueManager` filters and ranks plagiarism cases by risk severity (`CRITICAL`, `HIGH`), generating prioritized manual review action queues for faculty.

### Module 2: Student Performance Leaderboard Engine ([student_leaderboard.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/modules/dashboard/student_leaderboard.py))
* `StudentLeaderboardEngine` computes student quality ratings, maintainability scores, and risk flags across assignment submissions.

### Module 3: Executive Dashboard Service ([dashboard_service.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/modules/dashboard/dashboard_service.py))
* `ExecutiveDashboardService` orchestrates system analytics, high-risk case queues, and student performance leaderboards.

---

## 2. REST API Endpoints ([dashboard_endpoints.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/api/v1/endpoints/dashboard_endpoints.py))

* `GET /api/v1/dashboard/overview`
* `GET /api/v1/dashboard/high-risk-queue`
* `GET /api/v1/dashboard/student-leaderboard`

---

## 3. Automated Test Verification Results

### Phase 7 Unit Suite (`pytest tests/unit/test_phase7_dashboard_engine.py`)
```text
============================= test session starts =============================
platform win32 -- Python 3.14.3, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\avane\OneDrive - vit.ac.in\Desktop\VIT\11-FALL SEM-2026-27\PROJECT\backend

tests\unit\test_phase7_dashboard_engine.py ...                           [100%]

============================== 3 passed in 0.27s ==============================
```

* **Full Backend Test Suite:** **38/38 passed** (`100% success rate`).
