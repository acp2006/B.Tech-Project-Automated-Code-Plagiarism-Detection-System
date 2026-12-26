# [Implementation Plan] AUTOMATED CODE PLAGIARISM & STRUCTURAL DEFECT DETECTOR — Institutional UX & Architecture Upgrade

This plan details the full UX, structural, and visual upgrade of the **AUTOMATED CODE PLAGIARISM & STRUCTURAL DEFECT DETECTOR** into a serious, institutional academic code-integrity investigation platform for Faculty, HODs, and Administrators.

## User Review Required

> [!IMPORTANT]
> **Zero Fake Data Policy**: All statistics, risk counts, assignment lists, and comparison metrics will be populated strictly from live backend API endpoints (`/api/v1/dashboard/summary`, `/api/v1/dashboard/similarity-distribution`, `/api/v1/dashboard/attention-required`, `/api/v1/dashboard/recent-assignments`, `/api/v1/hise/matrix`, `/api/v1/hise/risk/high`). No hardcoded or mock metrics will be used.

> [!NOTE]
> **HISE Engine Centricity**: Rather than hiding results behind a single generic "Plagiarism Score", the platform will highlight HISE's 6-layer decomposition: Structural AST, Control Flow, Function Hierarchy, Call Graph, Complexity Profile, and Feature Vectors.

---

## Proposed Architectural & Component Changes

### 1. Dashboard Component Upgrade
#### [MODIFY] [DashboardView.tsx](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/frontend/src/components/DashboardView.tsx)
- Redesign the authenticated home screen as an **Institutional Code Integrity Overview**.
- **Real-Data KPI Cards Grid**: Submissions Analyzed, Files Analyzed, High-Risk Matches, Critical Matches (fetched from `/api/v1/dashboard/summary`).
- **Priority Review Panel**: Highlights critical cases requiring immediate faculty attention (`/api/v1/dashboard/attention-required`), displaying Submission A $\leftrightarrow$ Submission B, structural similarity %, evidence counts, and a direct `REVIEW →` button.
- **Recent Evaluations Table**: Lists active course assignments from `/api/v1/dashboard/recent-assignments` with completion state, risk classification, and results count.
- **Similarity Distribution Spectrum**: Renders similarity bands (Safe $\le 45\%$, Moderate $45-70\%$, High $70-90\%$, Critical $>90\%$) connected to `/api/v1/dashboard/similarity-distribution`.

### 2. Assignment Investigation & Workspace
#### [NEW] [AssignmentsWorkspace.tsx](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/frontend/src/components/AssignmentsWorkspace.tsx)
- Dedicated workspace for managing course evaluations.
- **Assignment Container Cards**: Displays assignment name, submission count, processing status, and risk distribution breakdown (Critical, High, Moderate, Safe counts).
- **Evaluation Action Bar**: `+ CREATE EVALUATION` modal launcher, language selector, and ZIP/file upload container.

### 3. HISE Investigation & Evidence Workspace
#### [NEW] [InvestigationWorkspace.tsx](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/frontend/src/components/InvestigationWorkspace.tsx)
- Decomposes pairwise comparison results into 6 distinct HISE structural layers:
  1. Structural AST Similarity %
  2. Control Flow Graph (CFG) Similarity %
  3. Function Structure Similarity %
  4. Call Graph Sequence Similarity %
  5. Cyclomatic Complexity Profile Similarity %
  6. 12-Dimensional Feature Vector Similarity %
- **"Why This Match Was Flagged" Evidence List**: Displays concrete structural evidence signals (matching function hierarchy, AST subtrees, control-flow structures, loop nesting).
- **Side-by-Side Code Diffing**: Dual code viewer panes with line numbers and line range highlights.

### 4. Interactive AST & Graph Visualizers
#### [MODIFY] [ASTViewer.tsx](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/frontend/src/components/ASTViewer.tsx)
- Interactive AST tree explorer with node expand/collapse, node type badges (`FunctionDef`, `If`, `For`, `Assign`, `Return`), line numbers, and real JSON AST node metadata.
#### [MODIFY] [SimilarityNetwork.tsx](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/frontend/src/components/SimilarityNetwork.tsx)
- Visualizes submission relationships as a cohort cluster graph where nodes represent student codebases and edge thickness represents pairwise HISE similarity.

### 5. Application Routing & Shell Integration
#### [MODIFY] [App.tsx](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/frontend/src/App.tsx)
- Integrates the updated navigation tabs (`Dashboard`, `Assignments`, `Analysis`, `Comparisons`, `Reports`, `Analytics`, `Settings`) and wires real data handlers.

---

## Verification Plan

### Automated Build & Type Checks
- Run `npm run build` in `frontend/` to ensure zero TypeScript errors.
- Run `pytest` in `backend/` to verify all backend API endpoints pass 100%.

### Manual Verification
- Log in with faculty credentials (`faculty@vit.ac.in` / `faculty123`).
- Verify Dashboard KPI metrics match backend API outputs exactly.
- Verify opening an assignment displays real submission risk counts and evidence signals.
- Verify side-by-side code diffing and HISE 6-layer decomposition metrics function correctly.
