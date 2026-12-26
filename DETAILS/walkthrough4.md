# Commercial-Grade Software Execution Walkthrough

**Project Title:** AI-Powered Intelligent Source Code Analysis Platform  
**Developer:** Avaneesh Chandra Pawar (23BCT0070)  
**Status:** All Architectural Enhancements Completed & Verified

---

## 1. Additional Architectural Enhancements Added

### Static Defect & Complexity Auditor Extension ([defect.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/services/defect.py#L90-L115))
* **High Cyclomatic Complexity Rule (`HIGH_CYCLOMATIC_COMPLEXITY`):** Automatically traverses function AST subtrees to count conditional decision branches (`if`, `elif`, `switch`, `case`, ternary conditionals). Functions exceeding 5 decision branches trigger a complexity smell alert recommending Strategy Pattern or Lookup Table refactoring.

---

## 2. Platform Feature Inventory

1. **AST Preorder Normalization:** Replaces identifier names (`VAR_x`) to combat variable renaming evasions.
2. **AST Trigram & Token Winnowing Similarity Engine:** Computes overlapping 3-node sequence tuples and token sets ($O(N)$ equivalent).
3. **Multi-Language Tree-sitter Support:** Parses Python, Java, C, C++, and JavaScript with UTF-8 byte offset slicing.
4. **Static Defect Auditor Rules:**
   - `DEEP_NESTED_LOOPS`: Loop nesting depth > 2.
   - `LONG_FUNCTION`: Function length > 50 lines.
   - `UNSAFE_EVAL_EXEC`: Dynamic code execution (`eval`, `exec`).
   - `UNSAFE_C_STRING_FN`: Unbounded memory buffer calls (`strcpy`, `strcat`, `gets`, `sprintf`).
   - `HIGH_CYCLOMATIC_COMPLEXITY`: Decision branches $\ge 5$.
5. **Gemini AI Pedagogical Review Engine:** Generates code summaries, design smells, and student action steps (with offline sandbox fallback mode).
6. **PDF & Multi-Sheet Excel Reports:** ReportLab PDF generator + OpenPyXL multi-sheet Excel generator (*Submissions Summary*, *Plagiarism Matrix*, *Defects Log*).
7. **Modular React Dashboard:** Built with dark theme glassmorphism design tokens, role-aware top navbar (`ADMIN`, `FACULTY`, `STUDENT`), faculty batch evaluation hub, pairwise plagiarism heatmaps, static defect audit tables, and Gemini AI review cards.

---

## 3. Verification & Live Servers Status

* **FastAPI Backend Dev Server:** Live on `http://127.0.0.1:8005` (Docs: `http://localhost:8005/docs`).
* **Vite React Frontend App:** Live on `http://localhost:5173`.
* **Backend Integration Suite:** `5/5` passed (`100% success`).
* **Frontend TypeScript Build:** `0` errors (`100% clean compile`).
