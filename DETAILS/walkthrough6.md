# Phase 3 — Intelligent Structural Similarity Engine Walkthrough

**Project Title:** AI-Powered Intelligent Source Code Analysis Platform  
**Developer:** Avaneesh Chandra Pawar (23BCT0070)  
**Status:** Phase 3 Stages 1 through 10 Completed & Verified

---

## 1. Architecture Summary

Phase 3 introduces a multi-dimensional structural comparison pipeline comparing abstract syntax tree logic instead of text formatting:
* **Stage 1 (Orchestrator):** `StructuralSimilarityEngineService` orchestrates comparison stages for Submissions A and B.
* **Stage 2 (Node Topology & Depth Comparator):** `NodeComparator` computes AST type 3-gram sequence Jaccard similarity ($S_{\text{node}}$) and tree node volume ratios.
* **Stage 3 (Function & Component Matcher):** `FunctionMatcher` extracts functions, methods, and classes, matching structurally equivalent declarations ($S_{\text{func}}$).
* **Stage 4 (Loop Structure Analyzer):** `LoopAnalyzer` extracts `for`, `while`, and `do-while` loops and matches nesting depth levels ($S_{\text{loop}}$).
* **Stage 5 (Conditional Branch Analyzer):** `ConditionalAnalyzer` matches `if`, `else`, `switch`, `case`, and ternary conditional paths ($S_{\text{cond}}$).
* **Stage 6 (Call Graph Comparator):** `CallGraphComparator` matches function/method invocation dependency streams ($S_{\text{call}}$).
* **Stage 7 (Configurable Formula):** `ConfigurableScorer` combines scores using configurable weights:
  $$\text{Score} = (0.40 \times S_{\text{node}}) + (0.20 \times S_{\text{func}}) + (0.20 \times S_{\text{control}}) + (0.10 \times S_{\text{call}}) + (0.10 \times S_{\text{comp}})$$
* **Stage 8 (Confidence Classifier):** Classifies scores into `VERY_HIGH` ($\ge 80\%$), `HIGH` ($60-79\%$), `MEDIUM` ($40-59\%$), and `LOW` ($< 40\%$).
* **Stage 9 (Database Persistence):** Stores scores, matched components, and explanation payloads in `StructuralComparisonDB`.
* **Stage 10 (REST API Routes):** `POST /api/compare`, `POST /api/compare/all`, `GET /api/comparison/{id}`.

---

## 2. Folder Structure (`backend/app/modules/similarity/`)

```text
backend/app/modules/similarity/
├── node_comparator.py          # Stage 2: Node topology, depth & type 3-grams
├── function_matcher.py         # Stage 3: Function, class & method matcher
├── loop_analyzer.py            # Stage 4: For, while, do-while & nesting level matcher
├── conditional_analyzer.py     # Stage 5: If, switch, case & ternary matcher
├── call_graph_comparator.py    # Stage 6: Function invocation call graph matcher
├── scorer.py                   # Stage 7 & 8: Configurable formula & confidence classifier
└── comparison_service.py       # Stage 1 & 9: Service orchestrator & DB persistence
```

---

## 3. Database Changes (`models.py`)

Added `StructuralComparisonDB` table ([models.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/infrastructure/db/models.py#L173)):

```python
class StructuralComparisonDB(Base):
    __tablename__ = "structural_comparisons"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    submission_a_id = Column(String(36), ForeignKey("submissions.id", ondelete="CASCADE"), nullable=False)
    submission_b_id = Column(String(36), ForeignKey("submissions.id", ondelete="CASCADE"), nullable=False)
    similarity_score = Column(Float, nullable=False)
    node_structure_score = Column(Float, nullable=False)
    function_match_score = Column(Float, nullable=False)
    control_flow_score = Column(Float, nullable=False)
    call_graph_score = Column(Float, nullable=False)
    complexity_score = Column(Float, nullable=False)
    confidence_level = Column(String(20), nullable=False)  # VERY_HIGH, HIGH, MEDIUM, LOW
    matched_components = Column(JSON, nullable=True)
    explanation_data = Column(JSON, nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
```

---

## 4. API Endpoints Map

* `POST /api/compare`: Executes multi-dimensional structural comparison between two submissions.
* `POST /api/compare/all`: Executes batch pairwise comparisons across all stored submissions.
* `GET /api/comparison/{id}`: Returns detailed structural comparison breakdown, confidence score, and matched component inventories.

---

## 5. Testing Results

### Phase 3 Unit & Integration Suite (`pytest tests/unit/test_phase3_similarity_engine.py`)
```text
============================= test session starts =============================
platform win32 -- Python 3.14.3, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\avane\OneDrive - vit.ac.in\Desktop\VIT\11-FALL SEM-2026-27\PROJECT\backend

tests\unit\test_phase3_similarity_engine.py .......                      [100%]

============================== 7 passed in 0.65s ==============================
```
* **Full Backend Suite Status:** **16/16 tests passing** (0 failures).

---

## 6. Performance Notes

* **Time Complexity:** $O(N)$ tree preorder traversal and $O(M)$ set Jaccard operations per submission pair, enabling high throughput cross-comparison across thousands of student submissions.
* **Refactoring Neutrality:** Variable renaming (`marks` vs `total`), comment additions, whitespace alterations, or formatting changes yield **0 impact** on similarity scoring due to Stage 5 AST Normalization and Node Type Trigram indexing.
