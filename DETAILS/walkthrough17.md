# CodeSage AI — Phase 8 Intelligent Visual Analytics Engine Walkthrough

**Product Name:** **CodeSage AI**  
**Tagline:** *"Beyond Plagiarism. Understand Every Line of Code."*  
**Developer:** Avaneesh Chandra Pawar (23BCT0070)  
**Status:** Phase 8 Intelligent Visual Analytics Engine Completed & Verified

---

## 1. Enterprise UI Components Implemented

### 1. 8-Tab Sidebar Navigation System ([SidebarNav.tsx](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/frontend/src/components/SidebarNav.tsx))
* Tabs: *Dashboard Overview*, *Assignments*, *NxN Similarity Matrix*, *High Risk Cases*, *Code Inspector*, *Code Quality*, *Visual Analytics*, *Reports Export*.

### 2. Interactive NxN Similarity Heatmap Matrix ([SimilarityHeatmapMatrix.tsx](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/frontend/src/components/SimilarityHeatmapMatrix.tsx))
* Student-by-student matrix ($S_1 \dots S_N \times S_1 \dots S_N$) with Green ($< 35\%$), Yellow ($35-60\%$), Orange ($60-80\%$), and Red ($> 80\%$) color mapping and hover evidence tooltips.

### 3. High-Risk Plagiarism Case Queue ([HighRiskQueue.tsx](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/frontend/src/components/HighRiskQueue.tsx))
* Prioritized cards (`CRITICAL`, `HIGH`) with matched evidence badges, similarity score %, and "Inspect Evidence" trigger.

### 4. Side-by-Side HISE Comparison Inspector ([SideBySideInspector.tsx](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/frontend/src/components/SideBySideInspector.tsx))
* Dual code viewer (Student A vs Student B) with line numbers, 6-Layer HISE Score breakdown (AST 30%, Feature 20%, Control Flow 20%, Call Graph 15%, Complexity 5%, AI Semantic 10%), Evidence metrics, and Gemini AI explanation.

### 5. Code Quality & Defect Distribution ([QualityAnalytics.tsx](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/frontend/src/components/QualityAnalytics.tsx))
* Maintainability Index (88.5/100), Cognitive Complexity (2.4 CC), defect count, and security vulnerability rate.

### 6. Visual Analytics Dashboard ([VisualAnalytics.tsx](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/frontend/src/components/VisualAnalytics.tsx))
* Language breakdown progress bar (Python 65%, C++ 18%, Java 10%, C 5%, JS 2%).

### 7. Multi-Format Enterprise Reports Center ([ReportsCenter.tsx](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/frontend/src/components/ReportsCenter.tsx))
* PDF, Excel, and CSV download cards with 1-click batch generation.

---

## 2. Automated Test Verification Results

* **TypeScript Compiler (`npx tsc --noEmit`):** **0 errors**.
* **Full Backend Pytest Suite:** **41/41 passed** (`100% success rate`).
