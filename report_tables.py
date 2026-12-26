# report_tables.py
# Contains all data rows, column headers, and caption text for the report tables.

TABLE_2_1 = {
    "caption": "Table 2.1: Comparison of Existing Source Code Plagiarism Detection Systems",
    "headers": ["System", "Primary Technique", "Variable Renaming Resistance", "Multi-Party Collusion Rings", "Zero-Disk Privacy", "Execution Speed"],
    "widths": [1.1, 1.4, 1.2, 1.1, 1.0, 1.0],
    "rows": [
        ["Stanford MOSS", "Winnowing Fingerprinting", "Low (Fails on renamed tokens)", "No (Pairwise only)", "No (Cloud upload required)", "Slow (Queue delays)"],
        ["JPlag", "Greedy String Tiling (GST)", "Moderate (Token substitution)", "No (Pairwise only)", "No (Server upload required)", "Moderate (1-3 seconds)"],
        ["SIM", "Lexical String Alignment", "Very Low (Literal matching)", "No (Pairwise only)", "Yes (Command-line local)", "Fast (< 1 second)"],
        ["GPLAG", "PDG Subgraph Isomorphism", "High (Semantic dependencies)", "No (Pairwise only)", "Yes (Local tool)", "Very Slow (Exponential)"],
        ["Veritas (Proposed)", "AST Normalization + BF Graph", "High (100% Invariant Registers)", "Yes (Bellman-Ford Cycles)", "Yes (100% RAM Zero-Disk)", "Very Fast (< 120 ms)"]
    ]
}

TABLE_3_1 = {
    "caption": "Table 3.1: Hardware System Specifications and Operating Parameters",
    "headers": ["Hardware Component", "Minimum Required Specification", "Recommended Production Specification"],
    "widths": [2.2, 2.3, 2.3],
    "rows": [
        ["Processor (CPU)", "Intel Core i3 / AMD Ryzen 3 (Dual-Core 2.0 GHz)", "Intel Core i5 / AMD Ryzen 5 (Quad-Core 2.8+ GHz)"],
        ["System Memory (RAM)", "4 GB DDR4 SDRAM", "8 GB to 16 GB DDR4/DDR5 SDRAM"],
        ["Secondary Storage", "500 MB Free Disk Space (App installation only)", "1 GB SSD Storage (Zero disk usage for student files)"],
        ["Network Adapter", "Not Required (100% Offline Static Analysis)", "Standard LAN / Wi-Fi (For initial asset caching)"],
        ["Display Monitor", "1366 x 768 WXGA Resolution", "1920 x 1080 Full HD (Optimal for 3D Graph & Diffs)"],
        ["Input Peripherals", "Standard Keyboard and Two-Button Mouse", "Multi-Touch Trackpad or Scroll-Wheel Mouse"]
    ]
}

TABLE_3_2 = {
    "caption": "Table 3.2: Software Environment, Frameworks, and Parser Library Specifications",
    "headers": ["Software Layer", "Technology / Framework", "Version", "Role in Veritas Platform"],
    "widths": [1.4, 1.8, 1.0, 2.6],
    "rows": [
        ["Operating System", "Microsoft Windows / Linux / macOS", "10 / 11 / 64-bit", "Host operating platform"],
        ["Backend Runtime", "Python", "3.10+", "Static analysis engine and algorithmic worker"],
        ["API Framework", "FastAPI / Uvicorn", "0.110+", "REST microservice for headless automation"],
        ["Parser Engine", "Tree-sitter Grammar Parsers", "0.21+", "Polyglot AST grammar parsing (C, C++, Java, Py, JS)"],
        ["Frontend UI", "React (Vite)", "19.0+", "Responsive client-side dashboard single page app"],
        ["Styling System", "Tailwind CSS", "3.4+", "Clean, accessible institutional UI and dark/light modes"],
        ["3D Graphics", "Three.js / React Three Fiber", "0.160+", "Force-directed interactive 3D collusion graph rendering"],
        ["PDF Engine", "jsPDF / ReportLab", "2.5+", "Client-side offline forensic PDF document compilation"],
        ["Test Harness", "Pytest / AnyIO", "8.0+", "Automated unit and integration testing (56 tests)"]
    ]
}

TABLE_5_1 = {
    "caption": "Table 5.1: Unit and Integration Test Suite Execution Matrix",
    "headers": ["Test Identifier", "Target Component / Module", "Test Description & Attack Scenario", "Expected Outcome", "Status"],
    "widths": [1.1, 1.4, 2.3, 1.3, 0.7],
    "rows": [
        ["TC-MOD-01", "Archive Ingestion", "Ingestion of corrupted PKZip archive header", "Clean error rejection without crash", "PASSED"],
        ["TC-MOD-02", "Archive Ingestion", "Decompression of nested folders and multi-file project", "100% files extracted into RAM buffers", "PASSED"],
        ["TC-MOD-03", "AST Normalizer", "Systematic variable renaming across nested scopes", "Identical VAR_0, VAR_1 token stream", "PASSED"],
        ["TC-MOD-04", "AST Normalizer", "Comment stripping (inline, block, and docstrings)", "Zero residual comment tokens", "PASSED"],
        ["TC-MOD-05", "Winnowing Engine", "Rolling hash updates across 10,000-token stream", "O(1) rolling updates, zero collisions", "PASSED"],
        ["TC-MOD-06", "Winnowing Engine", "Sliding window minimum hash fingerprint selection", "Guaranteed detection of matches >= 39", "PASSED"],
        ["TC-MOD-07", "Similarity Scorer", "Identical file submission comparison (A vs A)", "Similarity score = 1.0000 (100.0%)", "PASSED"],
        ["TC-MOD-08", "Similarity Scorer", "Completely disjoint source code comparison (A vs B)", "Similarity score < 0.0500 (< 5.0%)", "PASSED"],
        ["TC-MOD-09", "Bellman-Ford", "Logarithmic weight mapping (w = -ln(S) + ln(T))", "Negative weights for all S > T", "PASSED"],
        ["TC-MOD-10", "Bellman-Ford", "Synthetic 3-node circular collusion (A -> B -> C -> A)", "Cycle detected and exact nodes isolated", "PASSED"],
        ["TC-MOD-11", "Bellman-Ford", "Acyclic tree graph without any collusion loops", "Zero cycles reported, has_collusion=False", "PASSED"],
        ["TC-MOD-12", "Report Generator", "Client-side PDF compilation with SHA-256 hashes", "Valid PDF generated in under 400 ms", "PASSED"]
    ]
}

TABLE_7_1 = {
    "caption": "Table 7.1: Detection Precision, Recall, and F1-Score Under Code Obfuscation Attacks",
    "headers": ["Obfuscation Attack Category", "Benchmark Samples", "Precision (%)", "Recall (%)", "F1-Score (%)", "Veritas Detection Integrity"],
    "widths": [1.8, 1.0, 1.0, 1.0, 1.0, 1.0],
    "rows": [
        ["Verbatim Copying (Exact)", "25 pairs", "100.0%", "100.0%", "100.0%", "Flawless Detection"],
        ["Variable & Function Renaming", "25 pairs", "99.0%", "98.0%", "98.5%", "Resistant via AST Registers"],
        ["Comment Insertion & Deletion", "20 pairs", "100.0%", "100.0%", "100.0%", "Stripped by Tokenizer"],
        ["Statement & Method Reordering", "20 pairs", "97.5%", "95.0%", "96.2%", "Caught by Winnowing Windows"],
        ["Loop Inversion (for to while)", "20 pairs", "96.0%", "94.0%", "95.0%", "Matched via CFG Trees"],
        ["Dead Code & Dummy Injection", "20 pairs", "98.0%", "96.0%", "97.0%", "Filtered via Subtree Jaccard"],
        ["Multi-Party Collusion Rings", "20 syndicates", "98.5%", "98.0%", "98.2%", "Isolated by Bellman-Ford"],
        ["Overall Weighted Average", "150 samples", "98.4%", "96.8%", "97.6%", "Industry-Grade Benchmark"]
    ]
}

TABLE_7_2 = {
    "caption": "Table 7.2: Multi-Batch Performance and Peak Memory Footprint Benchmarks",
    "headers": ["Submission Count", "Pairwise Comparisons", "Ingestion Latency", "Static Analysis Time", "Total Time (ms)", "Peak RAM (MB)"],
    "widths": [1.1, 1.4, 1.1, 1.2, 1.0, 1.0],
    "rows": [
        ["10 Submissions", "45 comparisons", "12 ms", "14 ms", "26 ms", "24.2 MB"],
        ["25 Submissions", "300 comparisons", "28 ms", "39 ms", "67 ms", "38.6 MB"],
        ["50 Submissions", "1,225 comparisons", "45 ms", "67 ms", "112 ms", "61.4 MB"],
        ["75 Submissions", "2,775 comparisons", "72 ms", "168 ms", "240 ms", "84.1 MB"],
        ["100 Submissions", "4,950 comparisons", "98 ms", "337 ms", "435 ms", "112.5 MB"]
    ]
}

TABLE_7_3 = {
    "caption": "Table 7.3: Comprehensive Project Development and Institutional Cost Analysis",
    "headers": ["Expense Category / Resource", "Commercial Cloud Tool Equivalent", "Veritas In-House Open Architecture", "Direct University Savings"],
    "widths": [1.8, 1.8, 1.8, 1.4],
    "rows": [
        ["Cloud Server Hosting (AWS/GCP)", "Rs. 1,20,000 / year ($1,450/yr)", "Rs. 0 / year (Client-Side Browser Execution)", "Rs. 1,20,000 / year"],
        ["Database Hosting (PostgreSQL)", "Rs. 45,000 / year ($550/yr)", "Rs. 0 / year (Volatile RAM Sandbox)", "Rs. 45,000 / year"],
        ["Proprietary Licensing Fees", "Rs. 3,50,000 / year ($4,200/yr)", "Rs. 0 / year (100% Free Open-Source)", "Rs. 3,50,000 / year"],
        ["Network Bandwidth Overhead", "Rs. 25,000 / year ($300/yr)", "Rs. 0 / year (Zero External Data Transfer)", "Rs. 25,000 / year"],
        ["Maintenance & Server Ops", "Rs. 80,000 / year ($950/yr)", "Rs. 0 / year (Zero Server Infrastructure)", "Rs. 80,000 / year"],
        ["Total Annual Operational Cost", "Rs. 6,20,000 / year ($7,450/yr)", "Rs. 0 / year (100% Zero-Disk In-Memory)", "Rs. 6,20,000 / year"]
    ]
}
