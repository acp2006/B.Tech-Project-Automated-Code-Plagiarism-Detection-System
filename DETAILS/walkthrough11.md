# Phase 5 — Feature Extraction Engine (Program DNA & Fingerprinting) Walkthrough

**Project Title:** AI-Powered Intelligent Source Code Analysis Platform  
**Developer:** Avaneesh Chandra Pawar (23BCT0070)  
**Status:** Feature Extraction Engine Completed & Verified

---

## 1. Feature Extraction Engine Modules Implemented

### Module 1: Algorithmic Complexity Estimator ([complexity_estimator.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/modules/features/complexity_estimator.py))
* `AlgorithmicComplexityEstimator` estimates Time Complexity ($O(1), O(N), O(N^2), O(N^3), O(2^N)$) and Space Complexity ($O(1), O(N)$) based on AST loop nesting depth and recursion indicators.

### Module 2: Program DNA Feature Extractor ([feature_extractor.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/modules/features/feature_extractor.py))
* `ProgramDNAFeatureExtractor` extracts 5 feature sets:
  - **Structural Features:** Functions, Classes, Loops, Conditions, Max Nesting Depth.
  - **Complexity Features:** Cyclomatic Complexity, Cognitive Complexity, LOC, Comment Ratio, Avg Function Size.
  - **Behavior Features:** Call Sites Count, Max Loop Nesting, Recursion Flag.
  - **Quality Features:** Maintainability Index, Quality Grade, Defect Count.
  - **Performance Features:** Time and Space Complexity estimates.

### Module 3: 12-D Numerical Vector Fingerprint Builder ([vector_builder.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/modules/features/vector_builder.py))
* `NumericalVectorFingerprintBuilder` maps every submission to a 12-element floating-point fingerprint vector:
  $$V = [\text{Functions}, \text{Loops}, \text{Conditions}, \text{Max Depth}, \text{Cyclomatic CC}, \text{Avg Fn Size}, \text{Recursion}, \text{Call Sites}, \text{Duplicates}, \text{MI Score}, \text{Comment Density}, \text{Cognitive CC}]$$

### Module 4: Feature Engine Service ([feature_service.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/modules/features/feature_service.py))
* `FeatureExtractionEngineService` orchestrates Program DNA feature extraction and 12-D numerical vector fingerprint generation.

---

## 2. Database Changes ([models.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/infrastructure/db/models.py#L207))

Added `FeatureProfileDB` table storing `submission_id`, `language`, `metrics_json`, `quality_json`, `complexity_json`, `performance_json`, `feature_vector` JSON array, and `created_at`.

---

## 3. REST API Routes ([features.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/api/v1/endpoints/features.py))

* `POST /api/v1/features/generate/{submission_id}`: Extracts Program DNA and feature vector for a submission.
* `GET /api/v1/features/{submission_id}`: Retrieves stored feature profile and numerical vector fingerprint.
* `POST /api/v1/features/all`: Batch generates feature vectors across all repository submissions.

---

## 4. Automated Test Verification Results

### Feature Engine Unit Suite (`pytest tests/unit/test_phase5_feature_engine.py`)
```text
============================= test session starts =============================
platform win32 -- Python 3.14.3, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\avane\OneDrive - vit.ac.in\Desktop\VIT\11-FALL SEM-2026-27\PROJECT\backend

tests\unit\test_phase5_feature_engine.py ....                            [100%]

============================== 4 passed in 0.79s ==============================
```

* **Full Backend Test Suite:** **31/31 passed** (`100% success rate`).
