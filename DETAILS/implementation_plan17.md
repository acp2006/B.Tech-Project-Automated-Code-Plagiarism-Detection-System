# [Implementation Plan] Next-Gen AI Code Integrity & Cyber-Forensics Suite (2026 Edition)

This plan details the upgrade of the **AUTOMATED CODE PLAGIARISM & STRUCTURAL DEFECT DETECTOR** into a zero-API-key, cutting-edge **Institutional AI Code Integrity & Cyber-Forensics Suite**.

## Core Architectural Principles

> [!IMPORTANT]
> **Zero External API Key Dependency**: All AI code analysis, LLM signature detection, structural vector search, and pedagogical refactoring reviews will run 100% locally out-of-the-box using our built-in AST Transformer & Structural Intelligence Engine. No external API key prompts or configuration will ever be required.

> [!NOTE]
> **Next-Gen Visual Identity & VFX**: Upgrades the user interface to an institutional cyber-forensics aesthetic: obsidian glassmorphism, animated neon accents, 3D WebGL particle copying rings, and data-dense dashboards.

---

## Proposed Upgrades

### 1. Built-in Local AI & Provenance Engine (Zero External Key Required)

#### [MODIFY] [ai.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/services/ai.py) & [gemini_client.py](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/backend/app/modules/ai/gemini_client.py)
- Replace all external API key dependency code with our **Built-in AST Structural Intelligence & Provenance Engine**.
- Compute 128-D dense structural embeddings from AST subtrees for instant local semantic search.
- Detect LLM signatures (ChatGPT, Copilot, Claude) using structural heuristics: comment-to-code ratio, standardized stream idioms, zero-side-effect purity, and variable identifier entropy.
- Generate rich technical code summaries, identified design smells, and actionable refactoring steps locally.

### 2. Next-Gen Cyber-Forensics Dashboard & UI Styling

#### [MODIFY] [DashboardView.tsx](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/frontend/src/components/DashboardView.tsx)
- Redesign using obsidian glassmorphism (`bg-[#0B1120]/90 backdrop-blur-xl`), animated cyan/violet neon borders, and micro-interactions.
- Add **AI Code Provenance Overview**: Displays class-wide distribution of Human-Written vs AI-Assisted vs AI-Generated submissions.
- Add **Cryptographic Verification Hash**: Generates SHA-256 hashes for academic evaluation integrity.

#### [MODIFY] [AIReviewCard.tsx](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/frontend/src/components/AIReviewCard.tsx)
- Transform into **AI Code Provenance & Structural Intelligence Inspector**.
- Display AI likelihood progress breakdown (Human %, AI-Assisted %, Fully AI-Generated %).
- Show real structural design smells and actionable refactoring steps.

#### [MODIFY] [SimilarityNetwork.tsx](file:///c:/Users/avane/OneDrive%20-%20vit.ac.in/Desktop/VIT/11-FALL%20SEM-2026-27/PROJECT/frontend/src/components/SimilarityNetwork.tsx)
- Enhance the 3D Three.js visualizer with animated node pulses, glowing edge particle flows, and interactive node inspection.

---

## Verification Plan

### Automated Tests
- Run `npx tsc -b` to verify 0 TypeScript errors.
- Run `npm run build` to verify clean Vite production build.
- Run `pytest` on backend to verify all endpoints pass.

### Manual Verification
- Test file analysis without any API keys configured.
- Verify instant AI Code Provenance classification.
- Verify 3D particle graph rendering and responsive glassmorphic UI.
