# Phase 5 — Gemini AI Pedagogical Review Engine Blueprint

**Project Title:** AI-Powered Intelligent Source Code Analysis Platform  
**Target:** Phase 5 Gemini AI Pedagogical Review & Refactoring Guidance Engine  
**Developer:** Avaneesh Chandra Pawar (Reg. No: 23BCT0070)

---

## Executive Summary

Phase 5 elevates the platform's AI review capabilities by integrating static analysis metrics directly into the LLM prompt context:
1. **Context-Aware Prompt Builder (`prompt_builder.py`):** Combines raw student source code with language details, AST structural metrics (LOC, Cyclomatic Complexity, Cognitive Complexity, Maintainability Index), and detected code defects to give Gemini full context.
2. **Gemini REST Client (`gemini_client.py`):** Communicates with the Google Gemini API (`gemini-1.5-flash`) via HTTP REST requests with strict JSON schema enforcement and timeout error handling.
3. **AI Service Orchestrator (`ai_service.py`):** Manages prompt construction, LLM response parsing, structured validation, and database persistence in `AIExplanationDB`.

---

## 1. Modular Directory Structure (`backend/app/modules/ai/`)

```text
backend/app/modules/ai/
├── prompt_builder.py           # Context-aware prompt constructor
├── gemini_client.py            # Async REST client for Gemini API
└── ai_service.py               # Orchestrator & DB persistence service
```

---

## 2. Gemini Response JSON Schema

```json
{
  "summary": "A 2-3 sentence technical summary of the code structure and logic approach.",
  "design_smells": [
    {
      "smell": "Name of Design Smell (e.g., High Cyclomatic Branching, Magic Constants)",
      "reason": "Pedagogical explanation of why this smell impacts maintainability."
    }
  ],
  "refactoring_tips": [
    {
      "tip": "Short title of advice (e.g., Extract Branching into Strategy Pattern)",
      "action": "Clear instructions for the student to implement the improvement."
    }
  ]
}
```

---

## 3. Phase 5 REST API Endpoints

* `POST /api/ai/review/{submission_id}`: Triggers context-aware Gemini LLM review for a submission.
* `GET /api/ai/review/{submission_id}`: Fetches stored AI explanation payload.

---

### Approval Gate

> [!IMPORTANT]
> **Please review the Phase 5 Gemini AI Review Blueprint above.**  
> Once approved, implementation of Phase 5 modules will begin immediately!
