# CodeSage AI — Release 1.0 Production Core Specification Blueprint

**Product Name:** **CodeSage AI**  
**Architecture:** **Source Code Intelligence Core (SCIC)**  
**Target:** Release 1.0 Production Core (University Production Readiness)  
**Developer:** Avaneesh Chandra Pawar (Reg. No: 23BCT0070)

---

## Executive Summary & SCIC Architecture Vision

**CodeSage AI Release 1.0** establishes the **Source Code Intelligence Core (SCIC)**. All downstream engines (AST Parser, Feature Vector Extractor, HISE Similarity, Quality Auditor, Gemini AI Reviewer, Reports Engine, Dashboard Analytics) revolve around a single unified processing core.

```mermaid
graph TD
    SCIC[Source Code Intelligence Core - SCIC]
    
    SCIC --> Mod1[Module 1: Assignment Management & Metadata]
    SCIC --> Mod2[Module 2: Submission Lifecycle State Machine]
    SCIC --> Mod3[Module 3: Async Processing Queue & Job Execution]
    SCIC --> Mod4[Module 4: Real-time Progress Tracker % & ETA]
    SCIC --> Mod5[Module 5: Analysis Versioning & Historical Audits]
    SCIC --> Mod6[Module 6: Enterprise Audit Logging System]
    SCIC --> Mod7[Module 7: System Health & Admin Diagnostics]
    SCIC --> Mod8[Module 8: Resilient Partial-Failure Error Recovery]
    SCIC --> Mod9[Module 9: SHA-256 Smart Hash Caching Engine]
    SCIC --> Mod10[Module 10: Structured Context-Aware AI Memory]
```

---

## 1. The 10 Enterprise Core Modules

### Module 1 — Assignment Management
* **Database Model (`assignments`):** `id`, `title`, `course_code`, `semester`, `subject`, `due_date`, `language`, `max_marks`, `description`, `created_by`, `created_at`.
* **Flow:** Faculty creates assignment $\rightarrow$ Students submit against assignment ID.

### Module 2 — Submission Lifecycle State Machine
* **States:** `UPLOADED` $\rightarrow$ `VALIDATED` $\rightarrow$ `PARSING` $\rightarrow$ `FEATURE_EXTRACTION` $\rightarrow$ `SIMILARITY_ANALYSIS` $\rightarrow$ `AI_REVIEW` $\rightarrow$ `COMPLETED` $\rightarrow$ `ARCHIVED`.

### Module 3 — Processing Queue & Background Execution
* **Worker Queue (`processing_jobs`):** Enqueues submission batches, processes jobs asynchronously, updates job status without blocking UI HTTP threads.

### Module 4 — Real-Time Progress Tracker
* **Progress API:** `GET /api/v1/jobs/{job_id}/progress`
* **Payload:** Step-by-step progress percentage (Extracting 80%, Parsing 55%, Similarity 20%), estimated time remaining (ETA in seconds), current stage name.

### Module 5 — Analysis Versioning & History
* **Analysis Versions:** Tracks sequential audit versions (`v1.0`, `v1.1`, `v2.0`) per assignment to compare student progress over time.

### Module 6 — Enterprise Audit Logging System
* **Database Model (`audit_logs`):** `id`, `timestamp`, `user_id`, `event_type`, `description`, `metadata_json`.

### Module 7 — System Health & Admin Diagnostics
* **Endpoint (`GET /api/v1/admin/health-diagnostics`):** CPU usage %, Memory consumption (MB), SQLite DB size (MB), active assignments count, total student submissions count, average processing latency (ms), Parser status, AI status.

### Module 8 — Resilient Error Recovery
* **Partial Failure Protection:** If File 17 in a 300-file archive fails syntax parsing, mark File 17 as `FAILED_PARSING` with exception stack trace, log to `audit_logs`, and continue processing remaining 299 files cleanly.

### Module 9 — Smart SHA-256 Hash Caching
* **SHA-256 Deduplication:** Computes SHA-256 hash of uploaded source code. If hash matches existing analysis record, reuse previous AST, feature vector, and defect calculations instantly.

### Module 10 — Structured Context-Aware AI Memory
* **Prompt Optimization:** AI receives structured evidence payloads (similarity %, HISE layer scores, matched components, defect density), preventing raw AST dumps, reducing Gemini token costs by $85\%$, and improving response speed.

---

## 2. Database Schema Extensions (`models.py`)

```python
class AssignmentDB(Base):
    __tablename__ = "assignments"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    title = Column(String(255), nullable=False)
    course_code = Column(String(50), nullable=False)
    semester = Column(String(50), nullable=False)
    subject = Column(String(100), nullable=False)
    due_date = Column(String(50), nullable=True)
    language = Column(String(50), nullable=False)
    max_marks = Column(Integer, default=100, nullable=False)
    description = Column(Text, nullable=True)
    created_by = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)


class AuditLogDB(Base):
    __tablename__ = "audit_logs"

    id = Column(String(36), primary_key=True, default=generate_uuid)
    event_type = Column(String(100), nullable=False)
    user_id = Column(String(36), nullable=True)
    description = Column(Text, nullable=False)
    metadata_json = Column(JSON, nullable=True)
    timestamp = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
```

---

## 3. Phase 8 REST API Route Map

* `POST /api/v1/assignments`: Creates a new assignment.
* `GET /api/v1/assignments`: Lists all assignments for course/semester.
* `GET /api/v1/admin/health-diagnostics`: Retrieves system CPU, RAM, DB size, and processing latency.
* `GET /api/v1/jobs/{job_id}/progress`: Returns real-time progress % and ETA.

---

### Approval Gate

> [!IMPORTANT]
> **Please review the CodeSage AI Release 1.0 Specification Blueprint above.**  
> Once approved, implementation of the 10 Enterprise Core Modules, Database Migrations, Processing Queue, System Health Diagnostics, and SHA-256 Hash Caching will begin immediately!
