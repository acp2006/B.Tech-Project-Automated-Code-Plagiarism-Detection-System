# Phase 6 — Hybrid Intelligent Similarity Engine (HISE) Walkthrough

**Project Title:** AI-Powered Intelligent Source Code Analysis Platform  
**Developer:** Avaneesh Chandra Pawar (23BCT0070)  
**Status:** Hybrid Intelligent Similarity Engine (HISE) Completed & Verified

---

## 1. 6-Layer HISE Engine Modules Implemented

### Layer Breakdown & Formula

$$\text{HISE Score} = (S_{\text{ast}} \times 0.30) + (S_{\text{feat}} \times 0.20) + (S_{\text{control}} \times 0.20) + (S_{\text{graph}} \times 0.15) + (S_{\text{comp}} \times 0.05) + (S_{\text{ai}} \times 0.10)$$

* **Layer 1: AST Structural Topology ($S_{\text{ast}}$):** Preorder AST 3-gram sequence Jaccard similarity ($30\%$).
* **Layer 2: 12-D Feature Vector Cosine ($S_{\text{feat}}$):** Cosine distance comparison of Program DNA fingerprints ($20\%$).
* **Layer 3: Control Flow Execution Logic ($S_{\text{control}}$):** Statement sequence & branching path matching ($20\%$).
* **Layer 4: Call Graph Invocation Stream ($S_{\text{graph}}$):** Function call site dependency streams ($15\%$).
* **Layer 5: Complexity Profile Delta ($S_{\text{comp}}$):** Cyclomatic complexity & Maintainability Index deltas ($5\%$).
* **Layer 6: AI Semantic Analysis ($S_{\text{ai}}$):** Gemini LLM semantic verification ($10\%$) — **invoked ONLY when pre-AI score $> 70\%$** for maximum scalability and speed.

---

### Key Modules Implemented

1. **HISE Config ([hise_config.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/modules/hise/hise_config.py)):** Defines configurable weights and threshold parameters.
2. **Feature Vector Similarity Engine ([feature_vector_sim.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/modules/hise/feature_vector_sim.py)):** Computes Cosine Similarity between 12-Dimensional feature vectors.
3. **Two-Stage Scalability Pipeline ([two_stage_pipeline.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/modules/hise/two_stage_pipeline.py)):** Stage 1 fast filtering eliminates non-matching pairs before invoking Stage 2 deep 6-layer HISE.
4. **HISE Evidence Engine ([evidence_engine.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/modules/hise/evidence_engine.py)):** Formats evidence payloads, assigns Confidence (`VERY_HIGH`, `HIGH`, `MEDIUM`, `LOW`), and determines Risk Level (`CRITICAL`, `HIGH`, `MODERATE`, `LOW`).
5. **HISE Service Orchestrator ([hise_service.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/modules/hise/hise_service.py)):** Orchestrates 6-layer comparisons and AI semantic triggers.

---

## 2. Database Changes ([models.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/infrastructure/db/models.py#L221))

Added `HISEComparisonDB` table storing `submission_a_id`, `submission_b_id`, `ast_score`, `feature_score`, `control_score`, `graph_score`, `complexity_score`, `ai_score`, `final_score`, `confidence`, `risk_level`, and `evidence_json`.

---

## 3. REST API Endpoints ([hise_endpoints.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/api/v1/endpoints/hise_endpoints.py))

* `POST /api/v1/similarity/compare`
* `POST /api/v1/similarity/all`
* `GET /api/v1/similarity/{id}`
* `GET /api/v1/evidence/{id}`
* `GET /api/v1/risk/high`

---

## 4. Automated Test Verification Results

### HISE Unit Suite (`pytest tests/unit/test_phase6_hise_engine.py`)
```text
============================= test session starts =============================
platform win32 -- Python 3.14.3, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\avane\OneDrive - vit.ac.in\Desktop\VIT\11-FALL SEM-2026-27\PROJECT\backend

tests\unit\test_phase6_hise_engine.py ....                               [100%]

============================== 4 passed in 0.33s ==============================
```

* **Full Backend Test Suite:** **35/35 passed** (`100% success rate`).
