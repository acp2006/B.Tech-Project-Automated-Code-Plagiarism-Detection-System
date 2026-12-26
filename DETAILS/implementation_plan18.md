# [Implementation Plan] Phase 7 — Evidence Intelligence & Investigation Workspace

This plan details the implementation of **Phase 7 — Evidence Intelligence & Investigation Workspace** for the **AUTOMATED CODE PLAGIARISM & STRUCTURAL DEFECT DETECTOR**.

## Critical Architectural Decisions

> [!IMPORTANT]
> **Complete Removal of External Generative AI**:
> - 100% of external LLM API dependencies (`GEMINI_API_KEY`, OpenAI, Claude, HTTP cloud clients) are completely removed from runtime.
> - The entire analysis engine runs deterministically and locally offline using the existing Python standard library and installed AST / Tree-sitter parsers.
> - Terminology across backend and frontend is updated to defensible academic terms (*Structural Intelligence*, *Evidence Engine*, *Semantic Similarity*, *Behavioral Similarity*, *Multi-Signal Agreement*, *Deterministic Risk Score*).

> [!NOTE]
> **Multi-Dimensional Evidence Profile**:
> - Replaces single-score outputs with a 6-layer structural decomposition, empirical evidence checklist, structural transformation detector, separated code quality/security defect breakdown, and persistent faculty review controls.

---

## Proposed Changes

### 1. Backend Architecture & Complete External AI Decoupling

#### [MODIFY] [backend/app/core/config.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/core/config.py)
- Remove `GEMINI_API_KEY` setting to eliminate external API configuration.

#### [MODIFY] [backend/app/services/ai.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/services/ai.py) & [backend/app/modules/ai/](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/modules/ai/)
- Replace external network calls with a 100% local, deterministic **Structural Intelligence & Evidence Service**.
- Analyze AST node topologies, CFG execution path matrices, McCabe cyclomatic complexity, identifier entropy, and structural metrics locally without network requests.

#### [MODIFY] [backend/app/api/v1/endpoints/hise_endpoints.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/api/v1/endpoints/hise_endpoints.py)
- Add `GET /api/v1/hise/investigation/{submission_a_id}/{submission_b_id}`: Returns complete 6-layer score breakdown, empirical evidence signals, detected transformations, code quality defects, and persistent faculty review notes.
- Add `POST /api/v1/hise/review`: Persistently saves faculty review status (`UNREVIEWED`, `UNDER_REVIEW`, `FLAGGED`, `CLEARED`, `REQUIRES_FURTHER_REVIEW`) and decision rationale notes in SQLite database.

---

### 2. Frontend Investigation Workspace & Structural Diff Inspector

#### [MODIFY] [frontend/src/components/InvestigationWorkspace.tsx](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/frontend/src/components/InvestigationWorkspace.tsx)
- Implement the comprehensive 6-section hierarchy:
  1. **Match Investigation Header**: Submission A vs B, Deterministic Risk Badge (*CRITICAL REVIEW*, *HIGH REVIEW PRIORITY*, *MODERATE REVIEW PRIORITY*, *LOW REVIEW PRIORITY*, *NO SIGNIFICANT MATCH*), HISE Similarity %, and Multi-Signal Agreement badge (*5 / 6 INDEPENDENT SIGNALS AGREE*).
  2. **Why This Match Was Flagged**: Empirical evidence checklist derived from real backend signals.
  3. **Similarity Profile**: Real 6-layer HISE breakdown bars (AST Topology, Control Flow, Function Structure, Call Graph, Complexity Profile, Feature Similarity).
  4. **Transformation Detection**: Categorized structural shift indicators (*Variable Renaming*, *Whitespace Changes*, *Comment Removal*, *Function Reordering*, *Equivalent Syntax Normalization*).
  5. **Structural Source Evidence**: Side-by-side dual code inspector with highlighted logic blocks.
  6. **Separated Code Quality & Security Audit**: Clear separation between plagiarism evidence and quality/defect evidence.
  7. **Faculty Review & Persistent Notes**: Interactive decision controls with persistent SQLite storage.

#### [MODIFY] [frontend/src/components/SideBySideInspector.tsx](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/frontend/src/components/SideBySideInspector.tsx)
- Upgrade side-by-side diffing to focus on structural/logical block matches, renamed identifiers, and control flow paths rather than raw character diffs. Replace external AI text with Structural Intelligence terminology.

#### [MODIFY] [frontend/src/services/api.ts](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/frontend/src/services/api.ts)
- Add `api.hise.getInvestigationDetail()` and `api.hise.saveReview()` to the TypeScript API layer.

---

## Verification Plan

### Automated Tests
- Run `pytest tests/` on the backend to verify all 44+ tests pass.
- Run `npx tsc -b` to verify 0 TypeScript errors.
- Run `npm run build` in `frontend/` to confirm a clean production build.

### Manual & Visual Verification
- Log in to `http://localhost:5174` with faculty credentials (`faculty@vit.ac.in` / `faculty123`).
- Open **Investigation Workspace** for high-risk and moderate-risk submission pairs.
- Verify that all 13 faculty investigation questions are answered clearly with real backend data.
- Save a faculty review decision (`FLAGGED` / `CLEARED`) with notes, refresh, and verify persistence.
- Confirm zero network calls to external LLMs and full offline functionality.
