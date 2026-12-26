# CodeSage AI — Phase 8 Intelligent Visual Analytics Engine Blueprint

**Product Name:** **CodeSage AI**  
**Target:** Phase 8 Intelligent Visual Analytics Engine (Release 1.0 Final UI Upgrade)  
**Developer:** Avaneesh Chandra Pawar (Reg. No: 23BCT0070)

---

## Executive Summary & Design Vision

**Phase 8** elevates **CodeSage AI** into a commercial-grade SaaS platform styled after **GitHub, Azure Portal, Vercel, and Datadog**. 

It introduces an **8-tab sidebar navigation system**, an **interactive NxN Similarity Heatmap Matrix**, a **Side-by-Side Comparison Inspector**, a **High-Risk Case Queue Manager**, and a **Visual Analytics Dashboard**.

```mermaid
graph TD
    App[CodeSage AI Main SaaS Layout] --> Sidebar[Sidebar Navigation System]
    
    Sidebar --> V1[Tab 1: Executive Dashboard Overview]
    Sidebar --> V2[Tab 2: Interactive NxN Similarity Heatmap]
    Sidebar --> V3[Tab 3: Prioritized High-Risk Queue]
    Sidebar --> V4[Tab 4: Side-by-Side Comparison Inspector]
    Sidebar --> V5[Tab 5: Code Quality & Defect Distribution]
    Sidebar --> V6[Tab 6: Advanced Visual Analytics]
    Sidebar --> V7[Tab 7: Multi-Format Reports Center]
    Sidebar --> V8[Tab 8: Assignments & Repository Inventory]
```

---

## 1. Core Visual Analytics Modules

### Tab 1 — Executive Dashboard Overview
* **Overview Stats Grid (9 Cards):** Assignments (10), Students (286), Files Processed (1,148), Comparisons (87,520), Avg Similarity (14%), High Risk Cases (4), Avg Quality (84%), Avg Complexity (`Medium`), Avg Processing Latency (142 ms).
* **Live Processing Status Bar:** Animated stage progress indicator (`Queued` $\rightarrow$ `Parsing` $\rightarrow$ `Feature Extraction` $\rightarrow$ `Similarity` $\rightarrow$ `AI Review` $\rightarrow$ `Completed`).

### Tab 2 — Interactive NxN Similarity Heatmap Matrix (`SimilarityHeatmapMatrix.tsx`)
* **Grid:** Student-by-student submission matrix ($S_1 \dots S_N \times S_1 \dots S_N$).
* **Color Spectrum:**
  * **Green ($< 30\%$):** Standard academic independence.
  * **Yellow ($30\% - 50\%$):** Low structural overlap.
  * **Orange ($50\% - 70\%$):** Moderate similarity.
  * **Red ($> 70\%$):** High/Critical similarity flag.
* **Hover Tooltip:** Shows exact score, confidence level, matched components count, and risk tag.

### Tab 3 — High-Risk Case Management Queue (`HighRiskQueue.tsx`)
* Prioritized cards (`CRITICAL`, `HIGH`) with matched evidence badges, similarity score %, and "View Details" trigger opening the Side-by-Side Inspector.

### Tab 4 — Side-by-Side Comparison Inspector (`SideBySideInspector.tsx`)
* **Left Pane:** Student A source code with line numbers.
* **Right Pane:** Student B source code with line numbers.
* **Center Pane:** 6-Layer HISE Score breakdown (AST 30%, Feature 20%, Control Flow 20%, Call Graph 15%, Complexity 5%, AI Semantic 10%), Evidence metrics, and Gemini AI match explanation.

### Tab 5 — Code Quality & Defect Distribution (`QualityAnalytics.tsx`)
* Maintainability index distribution, Cognitive Complexity ratings, security flaw visitor logs, and readability metrics.

### Tab 6 — Advanced Visual Analytics (`VisualAnalytics.tsx`)
* Programming language breakdown, similarity distribution, top defect categories, and engine latency metrics.

### Tab 7 — Multi-Format Reports Export Center (`ReportsCenter.tsx`)
* PDF, Excel, and CSV report download cards with 1-click batch generation.

---

## 2. Directory Structure Updates (`frontend/src/components/`)

```text
frontend/src/components/
├── SidebarNav.tsx                 # 8-tab sidebar navigation component
├── TopHeaderNav.tsx               # Global search, notifications, theme header
├── SimilarityHeatmapMatrix.tsx    # NxN interactive color matrix
├── HighRiskQueue.tsx              # Prioritized high-risk case cards
├── SideBySideInspector.tsx        # Dual-code side-by-side comparison pane
├── QualityAnalytics.tsx           # Maintainability & defect distribution cards
├── VisualAnalytics.tsx            # Graphical distribution metrics
└── ReportsCenter.tsx              # Multi-format PDF/Excel/CSV export cards
```

---

### Approval Gate

> [!IMPORTANT]
> **Please review the Phase 8 Intelligent Visual Analytics Engine Blueprint above.**  
> Once approved, implementation of the 8-tab Sidebar Navigation System, NxN Similarity Heatmap Matrix, Side-by-Side Comparison Inspector, and Visual Analytics pages will begin immediately!
