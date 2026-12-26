# Phase 7 — Executive Dashboard & High-Risk Queue Engine Blueprint

**Project Title:** AI-Powered Intelligent Source Code Analysis Platform  
**Target:** Phase 7 Executive Dashboard & High-Risk Case Queue Engine  
**Developer:** Avaneesh Chandra Pawar (Reg. No: 23BCT0070)

---

## Executive Summary

Phase 7 introduces the **Executive Dashboard & High-Risk Case Queue Engine**, transforming raw comparison results into actionable instructor intelligence:
1. **High-Risk Case Queue Manager (`high_risk_queue.py`):** Filters and ranks plagiarism cases by risk severity (`CRITICAL`, `HIGH`), generating manual review action queues for faculty.
2. **Student Performance Leaderboard Engine (`student_leaderboard.py`):** Computes student quality ratings, maintainability scores, and risk flags across multiple assignment submissions.
3. **Executive Dashboard Service (`dashboard_service.py`):** Aggregates system metrics, similarity network clusters, defect counts, and high-risk case queues into unified REST response payloads.

---

## 1. Modular Directory Structure (`backend/app/modules/dashboard/`)

```text
backend/app/modules/dashboard/
├── high_risk_queue.py          # High-risk case filter & queue manager
├── student_leaderboard.py      # Student performance & risk rating engine
└── dashboard_service.py        # Executive dashboard orchestrator & API service
```

---

## 2. Phase 7 REST API Endpoints

* `GET /api/v1/dashboard/overview`: Returns executive system stats, defect distributions, and overall health scores.
* `GET /api/v1/dashboard/high-risk-queue`: Returns prioritized queue of high-risk plagiarism cases (`CRITICAL`, `HIGH`).
* `GET /api/v1/dashboard/student-leaderboard`: Returns student performance ratings and maintainability indexes.

---

### Approval Gate

> [!IMPORTANT]
> **Please review the Phase 7 Executive Dashboard Blueprint above.**  
> Once approved, implementation of Phase 7 modules will begin immediately!
