# Modular Frontend UI & Engineering Walkthrough

**Project Title:** AI-Powered Intelligent Source Code Analysis Platform  
**Developer:** Avaneesh Chandra Pawar (23BCT0070)  
**Status:** Component Architecture & Modular UI Layer Completed

---

## 1. Modular React Component Architecture

Created reusable, production-quality React TypeScript components in `frontend/src/components/`:

### A. Role-Aware Navigation Bar ([Navbar.tsx](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/frontend/src/components/Navbar.tsx))
* Displays dark glassmorphism header, brand logo, current logged-in user profile, role status pill (`ADMIN`, `FACULTY`, `STUDENT`), session sign-out control, and quick **Batch Excel Export** for instructors.

### B. Pairwise Plagiarism Similarity Heatmap ([SimilarityHeatmap.tsx](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/frontend/src/components/SimilarityHeatmap.tsx))
* Renders structural plagiarism match cards with metric breakdown bars (`AST Trigram Structure %` vs `Token Identifier Jaccard %`), match severity color indicators, and inspector triggers.

### C. Static Defect & Vulnerability Table ([DefectTable.tsx](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/frontend/src/components/DefectTable.tsx))
* Filterable static defect auditor view with category buttons (`ALL`, `COMPLEXITY`, `SECURITY`, `SMELL`), severity pills (`HIGH`, `MEDIUM`, `LOW`), line number badges, and collapsible source code snippet drawers.

### D. Gemini AI Pedagogical Review Card ([AIReviewCard.tsx](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/frontend/src/components/AIReviewCard.tsx))
* Displays LLM executive summaries, identified design smells with pedagogical context, refactoring action steps, and ambient neon background glows.

### E. Source Code Line-by-Line Inspector ([CodeViewer.tsx](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/frontend/src/components/CodeViewer.tsx))
* Line-by-line syntax viewer highlighting specific lines flagged with defects or complexity smells.

---

## 2. Verification Results

* **Frontend Type Checking:** `npx tsc --noEmit` completed with **0 errors**.
* **Backend Integration Tests:** `python -m pytest` completed with **5/5 passing tests**.

---

## 3. How to Launch locally
```powershell
# 1. Start Backend API (Port 8000)
cd backend
.venv\Scripts\python -m uvicorn app.main:app --reload --port 8000

# 2. Start Frontend Dashboard (Port 5173)
cd frontend
npm run dev
```
