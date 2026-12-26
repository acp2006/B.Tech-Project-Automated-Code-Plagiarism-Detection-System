import hashlib
import re
from typing import Set, List, Dict, Any

class WinnowingEngine:
    """
    Part 1: The Winnowing Algorithm Engine (Textual Fingerprinting)
    Reference: Schleimer, Wilkerson, Aiken (SIGMOD 2003)
    Converts code into k-grams, hashes them, and selects a fingerprint subset using a sliding window.
    Catches exact copy-paste and whitespace/comment stripped modifications in milliseconds.
    """

    def __init__(self, k_gram_size: int = 50, window_size: int = 20):
        self.k = k_gram_size
        self.w = window_size

    def _normalize_code(self, code_text: str) -> str:
        """Removes all whitespace, comments, and forces lowercase for strict string filtering."""
        if not code_text:
            return ""
        # Remove single-line and multi-line comments across common languages
        no_comments = re.sub(r'(//.*)|(/\*[\s\S]*?\*/)|(#.*)|("""[\s\S]*?""")|(\'\'\'[\s\S]*?\'\'\')', '', code_text)
        # Strip all formatting, spaces, and convert to lowercase
        return "".join(no_comments.split()).lower()

    def generate_fingerprints(self, code_text: str) -> Set[int]:
        """Generates a bounded set of positional hashes representing the code document landscape."""
        normalized = self._normalize_code(code_text)
        if len(normalized) < self.k:
            if not normalized:
                return set()
            hash_val = int(hashlib.md5(normalized.encode('utf-8')).hexdigest()[:8], 16)
            return {hash_val}

        # Step 1: Create K-grams and hash them into integers
        hashes: List[int] = []
        for i in range(len(normalized) - self.k + 1):
            k_gram = normalized[i:i + self.k]
            hash_val = int(hashlib.md5(k_gram.encode('utf-8')).hexdigest()[:8], 16)
            hashes.append(hash_val)

        # Step 2: Implement the Sliding Window Selection Strategy
        fingerprints: Set[int] = set()
        if len(hashes) < self.w:
            return set(hashes)

        for i in range(len(hashes) - self.w + 1):
            window = hashes[i:i + self.w]
            min_val = min(window)
            fingerprints.add(min_val)

        return fingerprints

    def compute_jaccard_similarity(self, code_a: str, code_b: str) -> float:
        """Calculates exact lexical matching percentage via intersection over union of fingerprints."""
        fp_a = self.generate_fingerprints(code_a)
        fp_b = self.generate_fingerprints(code_b)

        if not fp_a or not fp_b:
            return 0.0

        intersection = fp_a.intersection(fp_b)
        union = fp_a.union(fp_b)

        return round(len(intersection) / len(union), 4)

    def compute_similarity(self, code_a: str, code_b: str) -> Dict[str, Any]:
        """Calculates detailed Winnowing score with overlap counts."""
        fp_a = self.generate_fingerprints(code_a)
        fp_b = self.generate_fingerprints(code_b)

        intersection = fp_a.intersection(fp_b)
        union = fp_a.union(fp_b)

        score = len(intersection) / len(union) if union else 0.0
        containment = len(intersection) / min(len(fp_a), len(fp_b)) if min(len(fp_a), len(fp_b)) > 0 else 0.0

        return {
            "similarity_score": round(score, 4),
            "similarity_percentage": round(score * 100, 2),
            "containment_score": round(containment, 4),
            "overlap_count": len(intersection),
            "total_fingerprints_a": len(fp_a),
            "total_fingerprints_b": len(fp_b)
        }


# --- QUICK VERIFICATION TEST ---
if __name__ == "__main__":
    engine = WinnowingEngine(k_gram_size=20, window_size=10)
    file_1 = "def add(a, b):\n    # This performs an addition\n    return a + b"
    file_2 = "def add( x , y ):\n    return x + y" # Added spaces, changed variable names, removed comment

    score = engine.compute_jaccard_similarity(file_1, file_2)
    print(f"--- Winnowing Lexical Match: {score * 100}% ---")
