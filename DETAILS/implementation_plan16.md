# [Implementation Plan] Phase 5 — Premium Faculty Dashboard Implementation

This plan details the implementation of **Phase 5 — Premium Faculty Dashboard Implementation** for the **AUTOMATED CODE PLAGIARISM & STRUCTURAL DEFECT DETECTOR**.

## Phase 5 Scope & Constraints

> [!IMPORTANT]
> **Strict Phase Scope Scoping**: Phase 5 focuses exclusively on perfecting the authenticated **Faculty Overview Dashboard** (`DashboardView.tsx`). No modifications will be made to external pages or deep analysis visualizers.

> [!NOTE]
> **Zero Mock Data & Real API Integrity**: 100% of dashboard metrics, priority review cases, recent assignments, and similarity distributions will be fetched directly from verified backend endpoints (`/api/v1/dashboard/summary`, `/api/v1/dashboard/attention-required`, `/api/v1/dashboard/recent-assignments`, `/api/v1/dashboard/similarity-distribution`). No mock data or hardcoded statistics will be used.

---

## Proposed Changes

### Component Architecture & Enhancements

#### [MODIFY] [DashboardView.tsx](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/frontend/src/components/DashboardView.tsx)
- Redesign the authenticated screen into an **Institutional Code Integrity Overview**.
- **Top Header**: Product Title `AUTOMATED CODE PLAGIARISM & STRUCTURAL DEFECT DETECTOR` & Subtitle `Institutional code-integrity analysis and structural review.` (marketing slogans removed). Includes user role pill (`FACULTY`) and refresh action.
- **Section 1 (Strongest Visual Priority) — ATTENTION REQUIRED**:
  - Source: `GET /api/v1/dashboard/attention-required`
  - Displays highest-priority cases with Risk level, Submission A, Submission B, Similarity %, Evidence count, and `REVIEW MATCH →` button.
  - If empty: Renders a clean institutional empty state (`NO CASES REQUIRE ATTENTION` — `No submissions currently meet the critical review threshold.`).
  - Clicking `REVIEW MATCH →` triggers the existing investigation/comparison workflow.
- **Section 2 — PRIMARY METRICS**:
  - Source: `GET /api/v1/dashboard/summary`
  - Displays 4 metric cards: `Submissions Analyzed`, `Files Parsed`, `High Risk Matches`, `Critical Matches`.
- **Section 3 — RECENT EVALUATIONS**:
  - Source: `GET /api/v1/dashboard/recent-assignments`
  - Compact table showing real course assignment records with submission counts, status badges, risk levels, and `Open Analysis →` links.
- **Section 4 — SIMILARITY DISTRIBUTION**:
  - Source: `GET /api/v1/dashboard/similarity-distribution`
  - Displays the 5 real similarity buckets (`0-20%`, `21-40%`, `41-60%`, `61-80%`, `81-100%`).
- **Assessment Data Management**:
  - Adds an explicit **"Assessment History & Data Management"** panel so faculty can selectively remove/clear previous assessment data or clear old batches when uploading a new assessment, while ensuring previous data is preserved unless explicitly removed by the user.
- **Loading & Error States**:
  - Implements `DashboardLoadingSkeleton` placeholders.
  - Implements clean `Unable to load analysis data` error state with `[RETRY]` button (internal stack traces hidden).

#### [MODIFY] [CodequirySubmissionsView.tsx](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/frontend/src/components/CodequirySubmissionsView.tsx)
- Remove fallback mock arrays (`sampleRows`) to adhere strictly to the **Zero Mock Data** mandate.

---

## Verification Plan

### Automated Verification
- Run `npx tsc --noEmit` to verify zero TypeScript errors.
- Run `npm run build` in `frontend/` to verify clean production build.
- Run `pytest` in `backend/` to verify backend integrity.

### Manual Visual QA
- Log in with faculty credentials (`faculty@vit.ac.in` / `faculty123`).
- Verify the dashboard visual hierarchy (Attention Required $\rightarrow$ Primary Metrics $\rightarrow$ Recent Evaluations $\rightarrow$ Similarity Distribution).
- Verify `REVIEW MATCH →` navigates directly to pair inspection.
- Verify loading skeletons render smoothly during data fetch.
- Verify empty states display properly when zero critical cases exist.
