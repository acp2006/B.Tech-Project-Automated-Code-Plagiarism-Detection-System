# Phase 6 — Multi-Format PDF, Multi-Sheet Excel & CSV Report Engine Blueprint

**Project Title:** AI-Powered Intelligent Source Code Analysis Platform  
**Target:** Phase 6 Multi-Format Enterprise Reporting Engine  
**Developer:** Avaneesh Chandra Pawar (Reg. No: 23BCT0070)

---

## Executive Summary

Phase 6 expands the reporting layer by offering three multi-format export engines:
1. **ReportLab PDF Generator (`pdf_generator.py`):** Produces single-submission print-ready PDF audit reports featuring executive summary metrics, structural similarity matrix, static quality grade, defect log table, and Gemini AI refactoring recommendations.
2. **OpenPyXL Multi-Sheet Excel Generator (`excel_generator.py`):** Produces multi-tab `.xlsx` workbooks containing:
   * Tab 1: `Submissions Inventory`
   * Tab 2: `Plagiarism Matrix` (AST & Token similarity % + Confidence)
   * Tab 3: `Defects & Security Log`
3. **CSV Export Engine (`csv_generator.py`):** Produces flat `.csv` audit logs for seamless integration with university LMS systems (Canvas, Moodle, Blackboard).

---

## 1. Modular Directory Structure (`backend/app/modules/reports/`)

```text
backend/app/modules/reports/
├── pdf_generator.py           # ReportLab PDF audit report generator
├── excel_generator.py         # OpenPyXL multi-sheet Excel report generator
├── csv_generator.py           # LMS-compatible CSV batch export engine
└── report_service.py          # Orchestrator & export service
```

---

## 2. Phase 6 REST API Endpoints

* `GET /api/reports/pdf/{submission_id}`: Downloads individual PDF audit document.
* `GET /api/reports/excel/batch`: Downloads multi-sheet Excel workbook for all repository submissions.
* `GET /api/reports/csv/batch`: Downloads flat CSV summary for university LMS integration.

---

### Approval Gate

> [!IMPORTANT]
> **Please review the Phase 6 Multi-Format Report Engine Blueprint above.**  
> Once approved, implementation of Phase 6 modules will begin immediately!
