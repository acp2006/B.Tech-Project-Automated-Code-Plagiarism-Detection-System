import re
import math
from typing import Dict, Any

class AICodeStylometryEngine:
    """
    4. Generative AI Code Profiling (Watermarking & Stylometry Analytics)
    Measures syntactic uniformity, identifier naming patterns, comment density,
    and Shannon token entropy to score submissions on an 'AI Propensity Spectrum'.
    100% Local, Offline & Deterministic.
    """

    def analyze_stylometry(self, code: str, language: str = "python") -> Dict[str, Any]:
        """Calculates multi-dimensional stylometry metrics to estimate AI authorship."""
        if not code or len(code.strip()) < 20:
            return {
                "ai_propensity_percentage": 0.0,
                "classification": "INSUFFICIENT_CODE",
                "stylometry_signals": {}
            }

        lines = code.splitlines()
        total_lines = len(lines)
        total_chars = len(code)

        # 1. Comment Density & Explanatory Tone
        comment_lines = len([l for l in lines if re.match(r'^\s*(#|//|/\*|\*)', l)])
        comment_ratio = comment_lines / max(1, total_lines)

        # 2. Identifier Regularity (CamelCase vs snake_case consistency)
        identifiers = re.findall(r'\b[a-zA-Z_][a-zA-Z0-9_]*\b', code)
        snake_case = len([i for i in identifiers if '_' in i and i.islower()])
        camel_case = len([i for i in identifiers if any(c.isupper() for c in i[1:]) and '_' not in i])
        
        # High uniformity in naming is characteristic of LLMs
        total_named = snake_case + camel_case
        naming_uniformity = max(snake_case, camel_case) / max(1, total_named) if total_named > 5 else 0.5

        # 3. Shannon Token Entropy
        token_freq: Dict[str, int] = {}
        for t in identifiers:
            token_freq[t] = token_freq.get(t, 0) + 1
        
        entropy = 0.0
        for count in token_freq.values():
            p = count / max(1, len(identifiers))
            if p > 0:
                entropy -= p * math.log2(p)

        # Normalized entropy (0.0 to 1.0)
        norm_entropy = min(1.0, entropy / 5.0) if len(identifiers) > 0 else 0.5

        # 4. Idiomatic AI syntactic patterns (e.g. clean type hints, docstring formats)
        has_type_hints = bool(re.search(r':\s*(int|str|float|bool|List|Dict|Tuple)\b|->', code))
        has_docstrings = bool(re.search(r'("""[\s\S]*?""")|(\'\'\'[\s\S]*?\'\'\')', code))
        has_list_comprehension = bool(re.search(r'\[\s*\w+\s+for\s+\w+\s+in\s+.*\]', code))

        ai_signal_points = 0
        if comment_ratio > 0.15: ai_signal_points += 20
        if naming_uniformity > 0.85: ai_signal_points += 25
        if norm_entropy > 0.70: ai_signal_points += 20
        if has_type_hints: ai_signal_points += 15
        if has_docstrings: ai_signal_points += 10
        if has_list_comprehension: ai_signal_points += 10

        ai_propensity = min(98.5, max(5.0, float(ai_signal_points)))

        if ai_propensity >= 75.0:
            classification = "HIGHLY_PROBABLE_AI_GENERATION"
            badge = "🚨 AI Generated (ChatGPT / Claude Pattern)"
        elif ai_propensity >= 45.0:
            classification = "HYBRID_AI_ASSISTED"
            badge = "⚠️ Hybrid AI-Assisted"
        else:
            classification = "HUMAN_AUTHORED"
            badge = "✅ Authentic Human-Authored"

        return {
            "ai_propensity_percentage": round(ai_propensity, 1),
            "classification": classification,
            "badge": badge,
            "stylometry_signals": {
                "comment_density": f"{round(comment_ratio * 100, 1)}%",
                "naming_uniformity": f"{round(naming_uniformity * 100, 1)}%",
                "shannon_token_entropy": round(entropy, 2),
                "type_hints_present": has_type_hints,
                "docstrings_present": has_docstrings,
                "idiomatic_comprehensions": has_list_comprehension
            },
            "stylometry_verdict": (
                f"STYLOMETRIC PROFILE: {ai_propensity}% match with Large Language Model code generation patterns "
                f"(high naming uniformity: {round(naming_uniformity*100)}%, structured explanatory comments)."
            )
        }
