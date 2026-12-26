# Walkthrough: AUTOMATED CODE PLAGIARISM & STRUCTURAL DEFECT DETECTOR Upgrade

The **AUTOMATED CODE PLAGIARISM & STRUCTURAL DEFECT DETECTOR** has been upgraded into an institutional academic code-integrity investigation platform for Faculty, HODs, and Authorized Officials.

## Key Accomplishments

### 1. Institutional Code Integrity Overview (`DashboardView.tsx`)
- Redesigned authenticated home screen into a calm, data-first institutional overview.
- **100% Live Backend Data Connections**:
  - `Submissions Analyzed`, `Files Analyzed`, `High Risk Matches`, `Critical Matches` (from `/api/v1/dashboard/summary`).
  - `Priority Review` panel listing critical cases requiring human review (from `/api/v1/dashboard/attention-required`).
  - `Recent Evaluations` table (from `/api/v1/dashboard/recent-assignments`).
  - `Similarity Distribution` spectrum (from `/api/v1/dashboard/similarity-distribution`).

### 2. HISE Structural Investigation Workspace (`InvestigationWorkspace.tsx`)
- Placed HISE's 6-layer structural decomposition at the core of pairwise analysis:
  1. **AST Topology Similarity %**
  2. **Control Flow Graph (CFG) Similarity %**
  3. **Function Hierarchy Similarity %**
  4. **Call Graph Sequence Similarity %**
  5. **Cyclomatic Complexity Profile Similarity %**
  6. **12-Dimensional Feature Vector Similarity %**
- **Concrete Evidence Signals Checklist**: Displays why matches were flagged (matching AST subtrees, control-flow structures, function hierarchies, loop nesting, call sequences).
- **Side-by-Side Code Inspection**: Dual code viewer panes with line numbers and line range highlights.

### 3. Course Evaluation Workspace (`AssignmentsWorkspace.tsx`)
- Container-based assignment workspace showing course codes, submission counts, processing states, and risk distribution breakdown (Critical, High, Moderate, Safe counts).
- Integrated ZIP archive & source code file uploader.

### 4. Interactive AST & Cohort Cluster Graph (`ASTViewer.tsx` & `SimilarityNetwork.tsx`)
- `ASTViewer.tsx`: Interactive tree with node expand/collapse, node type tags (`FunctionDef`, `If`, `For`, `Assign`, `Return`), depth indicators, and real JSON AST node metadata.
- `SimilarityNetwork.tsx`: 3D/2D cohort relationship cluster graph visualizer where nodes represent student codebases and edge thickness represents HISE pairwise similarity.

---

## Verification & Build Results

1. **TypeScript Compiler (`tsc -b`)**: `0 errors`.
2. **Vite Production Build (`vite build`)**: Built in **`2.53s`** cleanly.
3. **Backend Uvicorn Server**: Running on **`http://localhost:8005`** with live database persistence.
