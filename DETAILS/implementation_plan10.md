# Phase 6 — Hybrid Intelligent Similarity Engine (HISE) Blueprint

**Project Title:** AI-Powered Intelligent Source Code Analysis Platform  
**Target:** Signature Feature — Hybrid Intelligent Similarity Engine (HISE v1.0)  
**Developer:** Avaneesh Chandra Pawar (Reg. No: 23BCT0070)

---

## Executive Summary & Research Contribution

The **Hybrid Intelligent Similarity Engine (HISE)** represents the signature algorithmic contribution of this platform. Existing systems focus on a single dimension (MOSS = Text, JPlag = Tokens, AST tools = Trees, LLMs = Semantics). HISE combines **6 independent similarity layers** with a **two-stage scalability pipeline** and an **Evidence & Risk Engine**.

---

## 1. HISE 6-Layer Architecture

```mermaid
graph TD
    SubA[Submission A] --> Stage1[Stage 1: Fast Feature Vector Cosine Filtering]
    SubB[Submission B] --> Stage1
    
    Stage1 -- Candidate Pair --> Stage2[Stage 2: Deep 6-Layer HISE Engine]
    
    Stage2 --> Layer1[Layer 1: AST Structural Topology (30%)]
    Stage2 --> Layer2[Layer 2: 12-D Feature Vector Cosine (20%)]
    Stage2 --> Layer3[Layer 3: Control Flow Execution Logic (20%)]
    Stage2 --> Layer4[Layer 4: Call Graph Invocation Stream (15%)]
    Stage2 --> Layer5[Layer 5: Complexity Profile Delta (5%)]
    Stage2 --> Layer6[Layer 6: AI Semantic Analysis (10% - Only if Score > 70%)]
    
    Layer1 --> Scorer[Configurable Weighted Scoring Formula]
    Layer2 --> Scorer
    Layer3 --> Scorer
    Layer4 --> Scorer
    Layer5 --> Scorer
    Layer6 --> Scorer
    
    Scorer --> Evidence[Evidence & Risk Engine]
    Evidence --> DB[(HISEComparisonDB Table)]
```

---

## 2. Configurable Weighted HISE Formula

$$\text{HISE Score} = (S_{\text{ast}} \times W_1) + (S_{\text{feat}} \times W_2) + (S_{\text{control}} \times W_3) + (S_{\text{graph}} \times W_4) + (S_{\text{comp}} \times W_5) + (S_{\text{ai}} \times W_6)$$

Default Configurable Weights (`hise_config.json`):
* $W_1 = 0.30$ (AST Structural Topology)
* $W_2 = 0.20$ (12-D Feature Vector Cosine Similarity)
* $W_3 = 0.20$ (Control Flow Execution Logic)
* $W_4 = 0.15$ (Call Graph Invocation Stream)
* $W_5 = 0.05$ (Complexity Profile Delta)
* $W_6 = 0.10$ (AI Semantic Similarity — *invoked only when pre-AI score $> 70\%$*)

---

## 3. Evidence Engine & Confidence Matrix

### Confidence Classification:
* **Score $\ge 85\%$:** `VERY_HIGH` Confidence
* **$70\% - 84\%$:** `HIGH` Confidence
* **$50\% - 69\%$:** `MEDIUM` Confidence
* **$< 50\%$:** `LOW` Confidence

### Evidence Payload Structure:
```json
{
  "functions_matched_count": 8,
  "loop_structures_matched": 13,
  "conditions_matched": 12,
  "call_graph_match_pct": 96.0,
  "complexity_delta_pct": 3.0,
  "risk_level": "HIGH",
  "recommendation": "Manual faculty review recommended."
}
```

---

## 4. Modular Directory Structure (`backend/app/modules/hise/`)

```text
backend/app/modules/hise/
├── hise_config.py             # Configurable weight parameters & thresholds
├── feature_vector_sim.py       # Layer 2: Cosine similarity of 12-D feature vectors
├── two_stage_pipeline.py       # Two-Stage filtering for scalable pairwise comparisons
├── evidence_engine.py          # Evidence accumulator & risk classifier
└── hise_service.py             # Full 6-Layer HISE Orchestrator & DB persistence
```

---

## 5. HISE Database Schema (`models.py`)

```python
class HISEComparisonDB(Base):
    __tablename__ = "hise_comparisons"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    submission_a_id = Column(String(36), ForeignKey("submissions.id", ondelete="CASCADE"), nullable=False)
    submission_b_id = Column(String(36), ForeignKey("submissions.id", ondelete="CASCADE"), nullable=False)
    ast_score = Column(Float, nullable=False)
    feature_score = Column(Float, nullable=False)
    control_score = Column(Float, nullable=False)
    graph_score = Column(Float, nullable=False)
    complexity_score = Column(Float, nullable=False)
    ai_score = Column(Float, nullable=False, default=0.0)
    final_score = Column(Float, nullable=False)
    confidence = Column(String(20), nullable=False)  # VERY_HIGH, HIGH, MEDIUM, LOW
    risk_level = Column(String(20), nullable=False)  # CRITICAL, HIGH, MODERATE, LOW
    evidence_json = Column(JSON, nullable=True)
    status = Column(String(20), default="COMPLETED", nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
```

---

## 6. Phase 6 REST API Routes Map

* `POST /api/v1/similarity/compare`: Executes multi-layer HISE comparison for two submissions.
* `POST /api/v1/similarity/all`: Executes two-stage scalable pairwise HISE analysis across repository.
* `GET /api/v1/similarity/{id}`: Retrieves detailed HISE comparison breakdown.
* `GET /api/v1/evidence/{id}`: Retrieves Evidence Engine payload and risk recommendations.
* `GET /api/v1/risk/high`: Retrieves all high-risk and critical plagiarism cases.

---

### Approval Gate

> [!IMPORTANT]
> **Please review the Phase 6 HISE Blueprint above.**  
> Once approved, implementation of the 6-Layer HISE Engine, Two-Stage Pipeline, Evidence Engine, database models, and REST endpoints will begin immediately!
