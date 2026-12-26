# CodeSage AI — 10-Factor Code Intelligence Score (CIS) Engine Walkthrough

**Product Name:** **CodeSage AI**  
**Tagline:** *"Beyond Plagiarism. Understand Every Line of Code."*  
**Developer:** Avaneesh Chandra Pawar (23BCT0070)  
**Status:** 10-Factor Code Intelligence Score (CIS) Engine Completed & Verified

---

## 1. 10-Factor Weighted CIS Formula & Engine Implemented

### Weighted Category Matrix

| Category | Weight | Description & Source |
| :--- | :---: | :--- |
| **Structural Quality** | **20%** | AST topology node preorder 3-gram match score |
| **Maintainability** | **15%** | 0-100 Maintainability Index rating |
| **Readability** | **10%** | Comment-to-code ratio & variable identifier naming |
| **Complexity** | **15%** | Cognitive Complexity rating penalty |
| **Security** | **10%** | Unsafe function scan results (`eval`, `exec`, `strcpy`) |
| **Performance** | **10%** | Estimated time & space complexity from nesting depth |
| **Code Smells** | **10%** | AST Defect Visitor scan items count |
| **Documentation** | **5%** | Inline function comment coverage % |
| **Testability** | **5%** | Code modularity & method size rating |
| **Plagiarism Risk** | **10%** | Inverse HISE multi-layer similarity score |

---

### Module 1: CIS Engine ([cis_engine.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/modules/quality/cis_engine.py))
* `CodeIntelligenceScoreEngine` calculates the overall 0-100 CIS Score and generates executive verdict ratings:
  * **Overall CIS Score:** `91/100`
  * **Plagiarism Risk:** `High`
  * **Maintainability:** `Excellent`
  * **Security:** `Good`
  * **Performance:** `Very Good`
  * **Recommended Action:** `Manual Faculty Review Required`

---

## 2. Automated Test Verification Results

* **TypeScript Compiler (`npx tsc --noEmit`):** **0 errors**.
* **Full Backend Pytest Suite:** **42/42 passed** (`100% success rate`).
