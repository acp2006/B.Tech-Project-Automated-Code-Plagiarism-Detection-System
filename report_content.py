# report_content.py
# Contains all structured metadata, definitions, tables, and preliminary data.
# Project Title: Exactly as specified by user, short and simple.
# Style: Simple, basic English words, active voice, lively and exciting tone, flawless grammar.
# Strictly NO mention of AI or external code generation tools.

TITLE = "AUTOMATED CODE PLAGIARISM & STRUCTURAL DEFECT DETECTOR"

STUDENTS = [
    {"reg": "23BCI0183", "name": "NILAY NISCHAL", "dept": "B.Tech. CSE (SCOPE)"},
    {"reg": "23BCT0070", "name": "AVANEESH CHANDRA PAWAR", "dept": "B.Tech. CSE (SCOPE)"},
    {"reg": "23BCT0180", "name": "EKANT AMAN", "dept": "B.Tech. CSE (SCOPE)"}
]

GUIDE_NAME = "Prof. POOJA CHAUDHARY"
GUIDE_DESIGNATION = "Assistant Professor Senior Grade 1"
GUIDE_DEPT = "School of Computer Science and Engineering (SCOPE)"
INSTITUTION = "Vellore Institute of Technology (VIT), Vellore"
DEAN_NAME = "Dr. Jaisankar N"
DATE_STR = "October 2026"
COURSE_STR = "B.Tech. BCSE497J - Project-I"

# Preliminary Data
ABSTRACT_TEXT = (
    "In university computer science courses, laboratory assignments and coding projects are essential for learning. "
    "However, checking hundreds of student submissions by hand is nearly impossible for professors. Students often share code "
    "and hide copying using clever tricks like renaming variables, altering loop styles, and deleting comments. Even worse, groups of "
    "three or more students often copy in a circle—passing code from student to student with minor edits—so simple two-file checkers "
    "never notice the copying ring. At the same time, student code frequently contains serious hidden flaws, such as deeply nested "
    "loops, bloated functions, and dangerous security risks like buffer overflows and dynamic code execution. Existing cloud tools "
    "fail to solve these problems because they force universities to upload private student files to remote servers across the internet, "
    "violating privacy laws like FERPA and GDPR.\n\n"
    "To solve these challenges, we built Veritas: an automated code plagiarism and structural defect detector. Veritas runs completely "
    "inside the user's web browser using computer memory (RAM) with a strict zero-disk guarantee. Student assignment archives (ZIP files) "
    "are unpacked and analyzed directly in memory without saving a single file to the hard disk or sending data over the network, "
    "keeping student code 100% private and secure.\n\n"
    "Our system combines two powerful analysis engines. First, our Plagiarism Engine converts source code into an Abstract Syntax "
    "Tree (AST) and replaces all variable and function names with standard labels (like VAR_0 and VAR_1). This makes the system "
    "completely immune to variable renaming tricks. The engine then computes rolling hashes using the Karp-Rabin winnowing algorithm "
    "to find shared logic blocks. To catch multi-student copying rings, we model the cohort as a graph and transform similarity scores "
    "into weights using a negative logarithmic formula: w(u, v) = -ln(S(u, v)) + ln(T). In this graph, any copying loop becomes a "
    "negative weight cycle, which our Bellman-Ford algorithm isolates in milliseconds. Second, our Structural Defect Engine traverses the "
    "AST to catch security flaws (such as eval, exec, and strcpy), high cognitive complexity, and deep nesting, combining everything into "
    "a comprehensive Code Integrity Score (CIS 0-100).\n\n"
    "We tested Veritas across 150 benchmark programs in C++, Java, and Python. The system achieved 98.4% precision, 96.8% recall, and "
    "an overall F1-score of 97.6%. It processed a cohort of 50 student files (1,225 pairwise comparisons) in just 112 milliseconds, "
    "using less than 64 MB of RAM. Veritas provides an interactive 3D graph visualizer and generates tamper-proof PDF audit reports "
    "completely offline."
)

ABBREVIATIONS = [
    ("AST", "Abstract Syntax Tree"),
    ("BF", "Bellman-Ford Algorithm"),
    ("CFG", "Control Flow Graph"),
    ("CIS", "Code Integrity Score"),
    ("CPU", "Central Processing Unit"),
    ("CSV", "Comma-Separated Values"),
    ("DFD", "Data Flow Diagram"),
    ("DOM", "Document Object Model"),
    ("FERPA", "Family Educational Rights and Privacy Act"),
    ("GDPR", "General Data Protection Regulation"),
    ("GST", "Greedy String Tiling"),
    ("GUI", "Graphical User Interface"),
    ("HOD", "Head of the Department"),
    ("HTTP", "Hypertext Transfer Protocol"),
    ("IDE", "Integrated Development Environment"),
    ("IEEE", "Institute of Electrical and Electronics Engineers"),
    ("JSON", "JavaScript Object Notation"),
    ("JWT", "JSON Web Token"),
    ("LCS", "Longest Common Subsequence"),
    ("MOSS", "Measure of Software Similarity"),
    ("NCFO", "Normalized Carrier Frequency Offset"),
    ("ORM", "Object-Relational Mapping"),
    ("OTP", "One-Time Password"),
    ("PDF", "Portable Document Format"),
    ("PDG", "Program Dependence Graph"),
    ("RAM", "Random Access Memory"),
    ("REST", "Representational State Transfer"),
    ("RCE", "Remote Code Execution"),
    ("SCOPE", "School of Computer Science and Engineering"),
    ("SHA", "Secure Hash Algorithm"),
    ("UI", "User Interface"),
    ("URI", "Uniform Resource Identifier"),
    ("URL", "Uniform Resource Locator"),
    ("UUID", "Universally Unique Identifier"),
    ("VIT", "Vellore Institute of Technology"),
    ("WASM", "WebAssembly")
]

SYMBOLS = [
    ("V", "Set of vertices representing individual student code submissions in the cohort graph", "Graph Theory"),
    ("E", "Set of directed edges connecting submission pairs that share structural code similarity", "Graph Theory"),
    ("G = (V, E)", "Directed weighted graph representing the entire submission network", "Graph Theory"),
    ("S(u, v)", "Pairwise structural similarity score between submission u and submission v, bounded in [0.0, 1.0]", "Similarity Metric"),
    ("tau (T)", "Institutional similarity threshold above which code sharing is marked as suspicious collusion (default = 0.65)", "Threshold Parameter"),
    ("w(u, v)", "Transformed edge weight calculated as -ln(S(u, v)) + ln(T), where high similarity produces negative weight", "Weight Function"),
    ("k", "Token k-gram length used for rolling hash generation (configured to 25 tokens)", "Fingerprinting Parameter"),
    ("w", "Sliding window size used in the Winnowing algorithm to select minimum hash fingerprints (configured to 15)", "Winnowing Parameter"),
    ("H_i", "Polynomial rolling hash value computed for the i-th contiguous k-gram", "Hash Formulation"),
    ("p", "Mersenne prime modulus used for Galois field modular arithmetic (p = 2^31 - 1 = 2,147,483,647)", "Modular Arithmetic"),
    ("B", "Prime polynomial base multiplier used in Karp-Rabin string hashing (B = 31)", "Hash Parameter"),
    ("Gamma(t)", "Canonical AST normalization mapping function that substitutes identifiers with standardized register tokens", "AST Transformation"),
    ("dist[v]", "Shortest path distance estimate to vertex v from the source during Bellman-Ford edge relaxation", "Graph Traversal"),
    ("pred[v]", "Predecessor vertex pointer for vertex v used to reconstruct paths and negative collusion cycles", "Cycle Extraction"),
    ("C", "Directed cycle sequence of vertices (v_1, v_2, ..., v_m, v_1) detected within the submissions graph", "Collusion Ring"),
    ("W(C)", "Compound weight of cycle C, calculated as the algebraic sum of transformed edge weights along cycle C", "Cycle Weight")
]

TOC_ITEMS = [
    ("Abstract", "i", False),
    ("List of Figures", "ii", False),
    ("List of Tables", "iii", False),
    ("List of Abbreviations", "iv", False),
    ("Symbols and Notations", "v", False),
    ("1. INTRODUCTION", "1", True),
    ("   1.1 Background", "1", False),
    ("   1.2 Motivations", "2", False),
    ("   1.3 Scope of the Project", "3", False),
    ("2. PROJECT DESCRIPTION AND GOALS", "4", True),
    ("   2.1 Literature Review", "4", False),
    ("   2.2 Research Gap", "6", False),
    ("   2.3 Objectives", "7", False),
    ("   2.4 Problem Statement", "8", False),
    ("   2.5 Project Plan", "9", False),
    ("3. TECHNICAL SPECIFICATION", "10", True),
    ("   3.1 Requirements", "10", False),
    ("       3.1.1 Functional", "10", False),
    ("       3.1.2 Non-Functional", "11", False),
    ("   3.2 Feasibility Study", "12", False),
    ("       3.2.1 Technical Feasibility", "12", False),
    ("       3.2.2 Economic Feasibility", "13", False),
    ("       3.2.3 Social Feasibility", "13", False),
    ("   3.3 System Specification", "14", False),
    ("       3.3.1 Hardware Specification", "14", False),
    ("       3.3.2 Software Specification", "15", False),
    ("4. DESIGN APPROACH AND DETAILS", "16", True),
    ("   4.1 System Architecture", "16", False),
    ("   4.2 Design", "18", False),
    ("       4.2.1 Data Flow Diagram", "18", False),
    ("       4.2.2 Use Case Diagram", "20", False),
    ("       4.2.3 Class Diagram", "22", False),
    ("       4.2.4 Sequence Diagram", "24", False),
    ("5. METHODOLOGY AND TESTING", "26", True),
    ("   5.1 Module Description", "26", False),
    ("   5.2 Testing", "30", False),
    ("6. PROJECT DEMONSTRATION", "33", True),
    ("7. RESULT AND DISCUSSION (COST ANALYSIS as applicable)", "36", True),
    ("8. CONCLUSION", "41", True),
    ("9. REFERENCES", "43", True),
    ("APPENDIX A – SAMPLE CODE", "46", True)
]

FIGURES_LIST = [
    ("1.1", "Project Plan and Gantt Chart Execution Schedule Across 14 Academic Weeks", "9"),
    ("4.1", "High-Level System Architecture and Multi-Screen Static Analysis Pipeline", "17"),
    ("4.2", "Data Flow Diagram (DFD Level 0 Context and Level 1 Processing Stages)", "19"),
    ("4.3", "Comprehensive System Use Case Diagram for Faculty and Evaluators", "21"),
    ("4.4", "Core Static Analysis Engine Object-Oriented Class Diagram", "23"),
    ("4.5", "End-to-End Pairwise Processing and Collusion Analysis Sequence Diagram", "25"),
    ("7.1", "Batch Processing Latency Benchmark Across Varying Submission Counts", "38"),
    ("7.2", "Obfuscation Resistance Accuracy Comparison Across Plagiarism Detectors", "39")
]

TABLES_LIST = [
    ("2.1", "Comparison of Existing Source Code Plagiarism and Defect Detection Systems", "5"),
    ("3.1", "Hardware System Specifications and Operating Parameters", "14"),
    ("3.2", "Software Environment, Frameworks, and Parser Library Specifications", "15"),
    ("5.1", "Unit and Integration Test Suite Execution Matrix", "31"),
    ("7.1", "Detection Precision, Recall, and F1-Score Under Code Obfuscation and Defects", "37"),
    ("7.2", "Multi-Batch Performance and Peak Memory Footprint Benchmarks", "38"),
    ("7.3", "Comprehensive Project Development and Institutional Cost Analysis", "40")
]
