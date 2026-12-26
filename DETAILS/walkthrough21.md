# Walkthrough: Admin Oversight, Soft-Delete Assignment Vault & Institutional Chat

We have completed the implementation of full Super-Administrator institutional oversight, soft-delete assignment archiving, real-time activity monitoring, and direct Admin <-> Faculty communication.

---

## Key Changes Implemented

### 1. Soft-Delete Paradigm & Admin Deleted Records Vault
* **Faculty Experience**:
  * Faculty can delete assignments from their active course workbench using the delete button on each card.
  * When deleted, the assignment is marked `is_deleted = True` and immediately disappears from the Faculty's active roster.
* **Admin Experience**:
  * The deleted assignment is permanently preserved in the **Admin Deleted Records Vault** (`AdminControlCenter.tsx` $\rightarrow$ **Deleted Vault** tab).
  * Administrators can view the exact deletion provenance (who deleted it, course code, submission count, deletion timestamp) and can click **"Restore to Active"** at any time to re-enable it on the faculty portal.

### 2. Real-Time Faculty Activity & Audit Stream
* **Admin Monitor Feed** (`AdminControlCenter.tsx` $\rightarrow$ **Activity Monitor** tab):
  * Logs all faculty actions (assignment creation, zip uploads, HISE plagiarism scans, similarity reviews, and deletions) with timestamps and metadata.
  * Provides an audit trail for institutional compliance.

### 3. Institutional Direct Communications (Admin <-> Faculty Chat)
* **Floating & Expandable Comms Drawer** (`InstitutionalChat.tsx`):
  * Accessible from the bottom-right floating trigger button across the entire platform.
  * Faculty can send direct inquiries, plagiarism dispute escalations, and course queries to the Administrator.
  * Administrators can broadcast official directives or announcements to all faculty members.
  * Real-time polling with categorized message badges (`DIRECTIVE`, `DISPUTE`, `ANNOUNCEMENT`, `DIRECT`).

---

## Verification Results

* **Backend Unit Tests**: **`48 / 48 PASSED`** in `13.21s`.
* **Frontend TypeScript Build**: Clean production build in **`2.59s`** with **0 TypeScript errors**.
* **API Endpoints Live**:
  * `DELETE /api/v1/assignments/{id}` (Soft Delete)
  * `GET /api/v1/assignments/admin/vault` (Admin Deleted Vault)
  * `POST /api/v1/assignments/admin/restore/{id}` (Admin Restore)
  * `GET /api/v1/comms/messages` & `POST /api/v1/comms/send` (Direct Comms)
  * `GET /api/v1/comms/activity-feed` (Live Activity Stream)
