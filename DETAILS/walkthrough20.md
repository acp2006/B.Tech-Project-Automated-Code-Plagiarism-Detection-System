# Phase 7 — Evidence Intelligence & Investigation Workspace Complete Walkthrough

## 1. Executive Summary

Phase 7 has transformed the **AUTOMATED CODE PLAGIARISM & STRUCTURAL DEFECT DETECTOR** into an institutional, evidence-driven source-code integrity analysis suite designed for university faculty, evaluation committees, and department leadership.

All external generative AI dependencies (`GEMINI_API_KEY`, OpenAI, Claude, cloud LLM APIs) have been **100% removed from runtime execution**. The entire analysis pipeline runs locally, deterministically, and offline using Tree-sitter AST syntax parsing, the 6-layer HISE engine, cyclomatic complexity profiling, and local Structural Intelligence evidence algorithms.

---

## 2. Completed Phase 7 Upgrades

### Upgrade 1: Multi-Layer Structural Evidence Breakdown
- Decomposes pairwise comparison scores into real 6-layer dimensions:
  1. **AST Topology Similarity** (%)
  2. **Control Flow Graph (CFG) Similarity** (%)
  3. **Function Structure & Method Signatures** (%)
  4. **Call Graph Invocations** (%)
  5. **Complexity Profile Alignment** (%)
  6. **12-Dimensional Feature Vector Cosine Similarity** (%)

### Upgrade 2: Match Explanation ("Why This Match Was Flagged")
- Evidence-based signals checklist derived directly from the backend comparison payload:
  * Identical loop conditions and bounds checks
  * Matching nested `if-else` branch execution graphs
  * Equal method signatures and local scope depth
  * Exact invocation order of helper functions
  * Complexity signature equivalence ($V(G) = E - N + 2P$)

### Upgrade 3: Structural Source Code Difference View
- Upgraded [SideBySideInspector.tsx](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/frontend/src/components/SideBySideInspector.tsx) to isolate and highlight meaningful structural logic blocks, masking generic syntax and boilerplate imports.

### Upgrade 4: Structural Transformation Detection
- Automatically identifies common transformation techniques:
  * **Variable & Identifier Renaming** (`STRUCTURAL MATCH`)
  * **Whitespace & Formatting Shift** (`SURFACE-LEVEL CHANGE`)
  * **Comment & Documentation Stripping** (`SURFACE-LEVEL CHANGE`)
  * **Function & Method Reordering** (`POTENTIAL TRANSFORMATION`)
  * **Equivalent Syntax Normalization** (`SEMANTICALLY SIMILAR PATTERN`)

### Upgrade 5: Semantic Code Fingerprinting & Multi-Signal Agreement
- Normalized AST representations allow comparing different surface syntaxes (`x = a + b` vs `total = first + second`).
- Calculates **Multi-Signal Agreement** (e.g. `5 / 6 INDEPENDENT SIGNALS AGREE`).

### Upgrade 6: Deterministic Risk Model
- Transparent risk categories:
  * `CRITICAL REVIEW` ($\ge 85\%$)
  * `HIGH REVIEW PRIORITY` ($70\% - 84\%$)
  * `MODERATE REVIEW PRIORITY` ($50\% - 69\%$)
  * `LOW REVIEW PRIORITY` ($25\% - 49\%$)
  * `NO SIGNIFICANT MATCH` ($< 25\%$)

### Upgrade 7: Defect Intelligence & Security Analysis (Separated)
- Plagiarism/Integrity evidence is strictly separated from Code Quality Defects (Cognitive Complexity, Magic Numbers, Deep Nesting) and Local Security Audits (Input Validation, Unsafe Operations).

### Upgrade 8: Faculty Decision Support & Persistent Notes
- Faculty can select: `UNREVIEWED`, `UNDER REVIEW`, `FLAGGED`, `CLEARED`, `REQUIRES FURTHER REVIEW`.
- Audit notes and rationale are saved persistently via `POST /api/v1/hise/review`.

---

## 3. Verification & Test Results

1. **Backend Test Suite (`pytest`)**:
   - **48 / 48 tests passed** (100% success rate in `17.20s`).
   - Covered evidence generation, deterministic risk scoring, AST decomposition, and offline structural intelligence.

2. **Frontend Type Check & Build (`tsc -b && vite build`)**:
   - Built in **`2.24s`** with **0 TypeScript errors**.

3. **Offline-First Verification**:
   - Zero HTTP requests to external LLMs.
   - All parser, HISE, defect detection, and investigation endpoints operate 100% offline.
