# Phase 5 — Feature Extraction Engine (Program DNA & Fingerprinting) Blueprint

**Project Title:** AI-Powered Intelligent Source Code Analysis Platform  
**Target:** Feature Extraction Engine (Program DNA & 12-D Numerical Fingerprinting)  
**Developer:** Avaneesh Chandra Pawar (Reg. No: 23BCT0070)

---

## Executive Summary

The **Feature Extraction Engine** transforms raw source code and AST trees into a rich multi-dimensional **Program DNA Profile** and a **12-Dimensional Numerical Feature Vector**.

Instead of comparing raw ASTs directly, the Similarity Engine utilizes both AST topology and numerical feature vector cosine/Euclidean distance metrics, providing resilience against code restructuring evasions.

---

## 1. Program DNA Feature Extraction Breakdown

```mermaid
graph TD
    RawAST[AST & Source Code] --> Extractor[Feature Extraction Engine]
    
    Extractor --> Sub1[1. Structural Features]
    Extractor --> Sub2[2. Complexity Features]
    Extractor --> Sub3[3. Behavior Features]
    Extractor --> Sub4[4. Quality Features]
    Extractor --> Sub5[5. Performance Features]
    
    Sub1 --> Vector[12-Dimensional Numerical Feature Vector]
    Sub2 --> Vector
    Sub3 --> Vector
    Sub4 --> Vector
    Sub5 --> Vector
    
    Vector --> DB[(FeatureProfileDB Persistence)]
```

### 1. Structural Features
* Function Count, Method Count, Class Count, Interface Count.
* Loop Count (`for`, `while`, `do-while`), Nested Loop Count.
* Conditional Branch Count (`if`, `switch`, `case`, ternary).
* Exception Block Count (`try`, `catch`), Recursion Flag.

### 2. Complexity Features
* Cyclomatic Complexity ($1 + \text{Decision Nodes}$).
* Max Nesting Depth & Average Nesting Depth.
* Lines of Code (LOC) & Comment Ratio.
* Max Function Size & Average Function Size.

### 3. Behavior & Dependency Features
* Function & Method Call Count.
* Import & Library Dependency Stream.
* Inheritance & Polymorphism Signs.

### 4. Quality & Defect Smells
* Duplicate Code Ratio & Dead Code Signs.
* Unused Variable Count & Magic Constant Count.
* Deep Nesting Smells (>2) & Long Method Smells (>50 lines).

### 5. Performance & Algorithmic Complexity Estimator
* **Estimated Time Complexity:**
  - $O(1)$: No loops or recursion.
  - $O(N)$: Single loop over input.
  - $O(N^2)$: Nested loop (depth 2).
  - $O(N^3)$: Deeply nested loop (depth $\ge 3$).
  - $O(2^N)$: Recursive branching.
* **Estimated Space Complexity:** $O(1)$, $O(N)$, or $O(N^2)$ based on dynamic allocations and array instantiations.

---

## 2. 12-Dimensional Numerical Feature Vector Fingerprint

Every submission is mapped to a 12-element floating-point vector:
$$V = [f_1, f_2, f_3, f_4, f_5, f_6, f_7, f_8, f_9, f_{10}, f_{11}, f_{12}]$$

1. $f_1$: Function Count
2. $f_2$: Loop Count
3. $f_3$: Conditional Branch Count
4. $f_4$: Maximum AST Depth
5. $f_5$: Cyclomatic Complexity
6. $f_6$: Average Function Size (LOC)
7. $f_7$: Recursion Count
8. $f_8$: Call Graph Size (Total Call Expressions)
9. $f_9$: Duplicate Code Ratio
10. $f_{10}$: Maintainability Index Score (0-100)
11. $f_{11}$: Comment Density Ratio
12. $f_{12}$: Cognitive Complexity Score

---

## 3. Database Schema (`models.py`)

```python
class FeatureProfileDB(Base):
    __tablename__ = "feature_profiles"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    submission_id = Column(String(36), ForeignKey("submissions.id", ondelete="CASCADE"), nullable=False, unique=True)
    language = Column(String(50), nullable=False)
    metrics_json = Column(JSON, nullable=False)
    quality_json = Column(JSON, nullable=False)
    complexity_json = Column(JSON, nullable=False)
    performance_json = Column(JSON, nullable=False)
    feature_vector = Column(JSON, nullable=False)  # Array of 12 numbers
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
```

---

## 4. Phase 5 REST API Route Map

* `POST /api/v1/features/generate/{submission_id}`: Extracts Program DNA features and generates feature vector for a submission.
* `GET /api/v1/features/{submission_id}`: Retrieves stored feature profile and numerical vector fingerprint.
* `POST /api/v1/features/all`: Batch generates feature vectors across all repository submissions.
* `GET /api/v1/metrics/{submission_id}`: Retrieves aggregated metrics breakdown.

---

### Approval Gate

> [!IMPORTANT]
> **Please review the Feature Extraction Engine Blueprint above.**  
> Once approved, implementation of `feature_extractor.py`, `complexity_estimator.py`, `feature_service.py`, `FeatureProfileDB` model, and API endpoints will begin immediately!
