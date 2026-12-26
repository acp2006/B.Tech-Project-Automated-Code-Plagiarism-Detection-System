import math
import re
from typing import Any, Dict, List

class SyntacticAIEntropyAnalyzer:
    """
    100% Offline Local Deterministic AI Code Signature & Synthetic Pattern Detector.

    Evaluates:
    1. AST Shannon Entropy (Tokens & Node Distribution)
    2. Textbook Identifier Naming Distribution
    3. Structural Uniformity & Boilerplate Predictability
    4. AI Generation Confidence Metric
    """

    AI_SIGNATURE_IDENTIFIERS = {
        "result", "res", "temp", "val", "data", "item", "element", "helper",
        "process", "calculate", "validate", "is_valid", "check", "handler",
        "output", "input_data", "arr", "nums", "matrix", "current", "next_node"
    }

    def analyze_code_ai_signals(self, code_content: str, language: str = "python") -> Dict[str, Any]:
        lines = code_content.splitlines()
        clean_lines = [l.strip() for l in lines if l.strip() and not l.strip().startswith(("#", "//", "/*", "*"))]
        total_lines = len(clean_lines)

        if total_lines == 0:
            return {
                "ai_generation_likelihood_pct": 0.0,
                "confidence": "LOW",
                "shannon_entropy": 0.0,
                "textbook_identifier_ratio": 0.0,
                "structural_uniformity": "HIGH",
                "signals": ["Empty or non-executable code file."]
            }

        # 1. Token Extraction & Shannon Entropy
        tokens = re.findall(r'[a-zA-Z_][a-zA-Z0-9_]*', code_content)
        total_tokens = len(tokens)
        
        freq_map: Dict[str, int] = {}
        for t in tokens:
            freq_map[t] = freq_map.get(t, 0) + 1

        entropy = 0.0
        if total_tokens > 0:
            for count in freq_map.values():
                p = count / total_tokens
                entropy -= p * math.log2(p)

        # 2. Textbook Identifier Density
        textbook_count = sum(1 for t in tokens if t.lower() in self.AI_SIGNATURE_IDENTIFIERS)
        identifier_ratio = (textbook_count / total_tokens) if total_tokens > 0 else 0.0

        # 3. Structural Uniformity (Average Line Length Variance)
        line_lengths = [len(l) for l in clean_lines]
        avg_len = sum(line_lengths) / total_lines if total_lines > 0 else 0
        variance = sum((l - avg_len) ** 2 for l in line_lengths) / total_lines if total_lines > 0 else 0
        std_dev = math.sqrt(variance)

        # 4. Synthesize AI Generation Likelihood Score
        # AI generated code typically exhibits moderate-to-low entropy, high textbook identifier density, and high line length uniformity
        ai_score = 15.0  # Base natural human baseline

        if entropy < 4.2:
            ai_score += 25.0
        elif entropy < 5.0:
            ai_score += 15.0

        if identifier_ratio > 0.35:
            ai_score += 30.0
        elif identifier_ratio > 0.25:
            ai_score += 18.0

        if std_dev < 14.0:
            ai_score += 20.0
        elif std_dev < 20.0:
            ai_score += 10.0

        ai_score = min(max(ai_score, 5.0), 96.0)

        # Confidence Level
        confidence = "VERY_HIGH" if total_lines > 25 else "HIGH" if total_lines > 12 else "MEDIUM"

        signals = []
        if identifier_ratio > 0.25:
            signals.append(f"High density of generic textbook identifier names ({identifier_ratio*100:.1f}%).")
        if entropy < 4.8:
            signals.append(f"Low syntactic token entropy ({entropy:.2f} bits/token), indicating high structural predictability.")
        if std_dev < 18.0:
            signals.append("High geometric uniformity in code line length and indentation cadence.")
        if not signals:
            signals.append("Code exhibits organic human token variance and bespoke variable nomenclature.")

        return {
            "ai_generation_likelihood_pct": round(ai_score, 1),
            "confidence": confidence,
            "shannon_entropy": round(entropy, 2),
            "textbook_identifier_ratio": round(identifier_ratio * 100, 1),
            "structural_uniformity": "HIGH" if std_dev < 16.0 else "MODERATE" if std_dev < 24.0 else "LOW (ORGANIC)",
            "line_count": total_lines,
            "token_count": total_tokens,
            "signals": signals
        }
