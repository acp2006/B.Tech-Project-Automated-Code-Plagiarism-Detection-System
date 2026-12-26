import re
import hashlib
from typing import List, Set, Tuple, Dict, Any

class WinnowingEngine:
    """
    Screen 1: Textual Fingerprinting (Winnowing Algorithm)
    Reference: Schleimer, Wilkerson, Aiken (SIGMOD 2003)
    Language-Agnostic structural fingerprinting for instant exact & paraphrased copy detection.
    """

    def __init__(self, k_gram_size: int = 25, window_size: int = 15):
        self.k = k_gram_size
        self.w = window_size

    def clean_and_normalize(self, code: str) -> str:
        """Strips comments, string literals, and whitespace to extract pure token stream."""
        if not code:
            return ""
        # Remove multi-line comments /* ... */ and ''' ... '''
        code = re.sub(r'/\*[\s\S]*?\*/', '', code)
        code = re.sub(r"'''[\s\S]*?'''", '', code)
        code = re.sub(r'"""[\s\S]*?"""', '', code)
        # Remove single-line comments // and #
        code = re.sub(r'//.*', '', code)
        code = re.sub(r'#.*', '', code)
        # Convert to lowercase and strip all non-alphanumeric whitespace
        code = re.sub(r'\s+', '', code.lower())
        return code

    def compute_hashes(self, text: str) -> List[Tuple[int, int]]:
        """Generates k-gram polynomial rolling hashes with character positions."""
        if len(text) < self.k:
            # Fallback for short snippets
            hash_val = int(hashlib.md5(text.encode('utf-8')).hexdigest()[:8], 16)
            return [(hash_val, 0)]

        hashes = []
        for i in range(len(text) - self.k + 1):
            k_gram = text[i:i + self.k]
            h = int(hashlib.md5(k_gram.encode('utf-8')).hexdigest()[:8], 16)
            hashes.append((h, i))
        return hashes

    def select_fingerprints(self, hashes: List[Tuple[int, int]]) -> Set[int]:
        """Applies sliding window winnowing to select robust minimum hashes."""
        if not hashes:
            return set()
        
        if len(hashes) <= self.w:
            min_h = min(hashes, key=lambda x: x[0])[0]
            return {min_h}

        fingerprints = set()
        min_idx = -1

        for i in range(len(hashes) - self.w + 1):
            window = hashes[i:i + self.w]
            # Select rightmost minimum in window
            min_val = min(window, key=lambda x: x[0])
            fingerprints.add(min_val[0])

        return fingerprints

    def compute_similarity(self, code_a: str, code_b: str) -> Dict[str, Any]:
        """Calculates Jaccard overlap similarity between two codebases using Winnowing."""
        norm_a = self.clean_and_normalize(code_a)
        norm_b = self.clean_and_normalize(code_b)

        hashes_a = self.compute_hashes(norm_a)
        hashes_b = self.compute_hashes(norm_b)

        fps_a = self.select_fingerprints(hashes_a)
        fps_b = self.select_fingerprints(hashes_b)

        if not fps_a or not fps_b:
            return {
                "similarity_score": 0.0,
                "overlap_count": 0,
                "total_fingerprints_a": len(fps_a),
                "total_fingerprints_b": len(fps_b)
            }

        intersection = fps_a.intersection(fps_b)
        union = fps_a.union(fps_b)

        score = len(intersection) / len(union) if union else 0.0
        # Containment score: max overlap relative to smaller submission
        containment_score = len(intersection) / min(len(fps_a), len(fps_b)) if min(len(fps_a), len(fps_b)) > 0 else 0.0

        return {
            "similarity_score": round(score, 4),
            "containment_score": round(containment_score, 4),
            "overlap_count": len(intersection),
            "total_fingerprints_a": len(fps_a),
            "total_fingerprints_b": len(fps_b)
        }
