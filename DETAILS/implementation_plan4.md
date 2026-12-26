# Phase 3 — Intelligent Structural Similarity Engine Blueprint

**Project Title:** AI-Powered Intelligent Source Code Analysis Platform  
**Target:** Phase 3 Multi-Dimensional AST Structural Similarity Engine  
**Developer:** Avaneesh Chandra Pawar (Reg. No: 23BCT0070)

---

## Executive Summary

Phase 3 implements the **Intelligent Structural Similarity Engine**, which moves far beyond basic token Jaccard or text string diffing. The engine evaluates program logic across 5 structural dimensions:
1. **Node Structure & AST Topology** (40% Weight)
2. **Function & Class Signature Matching** (20% Weight)
3. **Control Flow Analysis (Loops & Conditionals)** (20% Weight)
4. **Call Graph & Recursion Dependency Traversal** (10% Weight)
5. **Structural Complexity Profile Delta** (10% Weight)

The result is a language-agnostic, multi-dimensional structural similarity score paired with a confidence classification (`VERY_HIGH`, `HIGH`, `MEDIUM`, `LOW`) and exact matched component inventories (matched functions, matched loops, matched conditions, matched call sites).

---

## 1. 10 Stage Pipeline Architecture

```mermaid
graph TD
    SubA[Normalized AST - Submission A] --> Stage1[Stage 1: Comparison Service Entry]
    SubB[Normalized AST - Submission B] --> Stage1
    
    Stage1 --> Stage2[Stage 2: Node Topology & Depth Comparison]
    Stage1 --> Stage3[Stage 3: Function & Class Matching]
    Stage1 --> Stage4[Stage 4: Loop Structure & Recursion Analysis]
    Stage1 --> Stage5[Stage 5: Conditional Branch Analysis]
    Stage1 --> Stage6[Stage 6: Call Graph Dependency Matching]
    
    Stage2 --> Stage7[Stage 7: Configurable Weighted Similarity Formula]
    Stage3 --> Stage7
    Stage4 --> Stage7
    Stage5 --> Stage7
    Stage6 --> Stage7
    
    Stage7 --> Stage8[Stage 8: Confidence Score Classification Engine]
    Stage8 --> Stage9[Stage 9: Database Persistence Engine]
    Stage9 --> Stage10[Stage 10: REST API Gateway]
```

---

## 2. Configurable Weighted Similarity Formula (Stage 7)

$$\text{Similarity Score} = (W_1 \times S_{\text{node}}) + (W_2 \times S_{\text{function}}) + (W_3 \times S_{\text{control}}) + (W_4 \times S_{\text{callgraph}}) + (W_5 \times S_{\text{complexity}})$$

Where default weights are configurable:
* $W_1 = 0.40$ (Node Topology & Type Trigrams)
* $W_2 = 0.20$ (Function & Class Components)
* $W_3 = 0.20$ (Loop & Conditional Control Flow)
* $W_4 = 0.10$ (Call Graph & Function Invocation Streams)
* $W_5 = 0.10$ (Complexity Delta Metrics)

---

## 3. Confidence Classification Matrix (Stage 8)

| Score Range | Confidence Level | Qualitative Meaning |
| :--- | :---: | :--- |
| **$\ge 80\%$** | `VERY_HIGH` | Near-identical AST logic structure. High probability of plagiarism / structural copy. |
| **$60\% - 79\%$** | `HIGH` | Strong structural similarity across core functions, loops, and control flow. |
| **$40\% - 59\%$** | `MEDIUM` | Moderate logic overlap. Common algorithmic patterns or boilerplate code. |
| **$< 40\%$** | `LOW` | Low structural match. Distinct algorithmic approaches. |

---

## 4. Module Directory Structure (`backend/app/modules/similarity/`)

```text
backend/app/modules/similarity/
├── node_comparator.py          # Stage 2: Node topology, depth & type n-grams
├── function_matcher.py         # Stage 3: Function, class & method matcher
├── loop_analyzer.py            # Stage 4: For, while, do-while & recursion matcher
├── conditional_analyzer.py     # Stage 5: If, switch, match & ternary matcher
├── call_graph_comparator.py    # Stage 6: Function invocation call graph matcher
├── scorer.py                   # Stage 7 & 8: Configurable formula & confidence classifier
└── comparison_service.py       # Stage 1 & 9: Full orchestrator & DB persistence
```

---

## 5. Phase 3 Database Table (`models.py`)

```mermaid
erDiagram
    STRUCTURAL_COMPARISONS {
        string id PK
        string submission_a_id FK
        string submission_b_id FK
        float similarity_score
        float node_structure_score
        float function_match_score
        float control_flow_score
        float call_graph_score
        float complexity_score
        string confidence_level
        json matched_components
        json explanation_data
        datetime created_at
    }
```

---

## 6. Phase 3 REST API Routes Map (Stage 10)

* `POST /api/compare`: Compares two specified submissions (`submission_a_id` vs `submission_b_id`).
* `POST /api/compare/all`: Executes batch pairwise comparisons across all repository submissions.
* `GET /api/comparison/{id}`: Returns detailed comparison report including matched functions, loops, conditions, call graphs, and explanation data.

---

### Approval Gate

> [!IMPORTANT]
> **Please review the Phase 3 Intelligent Structural Similarity Engine Blueprint above.**  
> Once approved, implementation of Stages 1 through 10 will begin immediately!
