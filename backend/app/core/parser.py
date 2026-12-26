import ast
import re
from typing import List, Dict, Any, Optional

try:
    import tree_sitter_languages
    from tree_sitter import Parser
    TREE_SITTER_AVAILABLE = True
except ImportError:
    TREE_SITTER_AVAILABLE = False


class ASTStructureEngine:
    """
    Multilingual Tree-sitter & Invariant AST Structural Logic Engine.
    Traverses syntax trees and extracts structural token node signatures,
    completely eliminating variable renaming and comment stripping disguise attempts.
    """

    def __init__(self):
        self.supported_languages = ["python", "javascript", "java", "cpp", "c", "go", "rust"]
        self.parsers: Dict[str, Any] = {}

        if TREE_SITTER_AVAILABLE:
            for lang in ["python", "javascript", "java", "cpp", "go", "rust"]:
                try:
                    ts_lang = tree_sitter_languages.get_language(lang)
                    parser = Parser()
                    parser.set_language(ts_lang)
                    self.parsers[lang] = parser
                except Exception:
                    pass

    def generate_ast_string(self, code: str, language: str = "python") -> str:
        """
        Parses source code into an Abstract Syntax Tree (AST) structure 
        and extracts an invariant text-string token path for structural similarity comparisons.
        """
        lang_lower = language.lower()
        if lang_lower == "c++":
            lang_lower = "cpp"

        # 1. Try Native Tree-sitter Parser if installed and configured
        if TREE_SITTER_AVAILABLE and lang_lower in self.parsers:
            try:
                parser = self.parsers[lang_lower]
                tree = parser.parse(bytes(code, "utf8"))
                cursor = tree.walk()

                structural_tokens: List[str] = []
                reached_root = False

                while not reached_root:
                    structural_tokens.append(cursor.node.type)

                    if cursor.goto_first_child():
                        continue
                    if cursor.goto_next_sibling():
                        continue

                    retracing = True
                    while retracing:
                        if not cursor.goto_parent():
                            retracing = False
                            reached_root = True
                        if cursor.goto_next_sibling():
                            retracing = False

                return "_".join(structural_tokens)
            except Exception:
                pass

        # 2. Resilient Python Native AST Invariant Parser Fallback
        if lang_lower == "python":
            try:
                parsed = ast.parse(code)
                tokens = []
                for node in ast.walk(parsed):
                    tokens.append(node.__class__.__name__)
                return "_".join(tokens)
            except Exception:
                pass

        # 3. Universal Polyglot Syntax Normalizer Fallback (Java, C, C++, JS, etc.)
        # Strips identifiers, strings, and whitespace while preserving keyword & operator topology
        clean = re.sub(r'/\*[\s\S]*?\*/', '', code)
        clean = re.sub(r'//.*', '', clean)
        clean = re.sub(r'#.*', '', clean)
        clean = re.sub(r'"[^"]*"', 'STR', clean)
        clean = re.sub(r"'[^']*'", 'STR', clean)
        clean = re.sub(r'\b\d+\b', 'NUM', clean)

        # Standard grammar node token replacement
        tokens = []
        for word in re.findall(r'[a-zA-Z_]+|[{}();,\[\]=+\-*/<>!&|]', clean):
            if word in {"def", "function", "public", "private", "static", "void", "int", "float", "double", "class", "struct"}:
                tokens.append("FUNCTION_DECL")
            elif word in {"for", "while", "do"}:
                tokens.append("LOOP_STMT")
            elif word in {"if", "else", "switch", "case"}:
                tokens.append("COND_STMT")
            elif word in {"return"}:
                tokens.append("RETURN_STMT")
            elif word in {"{", "}", "(", ")", ";", "=", "+", "-", "*", "/", "<", ">", "+=", "-="}:
                tokens.append(f"SYM_{word}")
            else:
                tokens.append("IDENTIFIER")

        return "_".join(tokens)

    def calculate_structural_similarity(self, code_a: str, code_b: str, language: str = "python") -> float:
        """Calculates Jaccard similarity across structural n-grams."""
        sig_a = self.generate_ast_string(code_a, language)
        sig_b = self.generate_ast_string(code_b, language)

        if not sig_a or not sig_b:
            return 0.0

        if sig_a == sig_b:
            return 1.0

        tokens_a = sig_a.split("_")
        tokens_b = sig_b.split("_")

        # 3-gram extraction
        def get_trigrams(toks):
            if len(toks) < 3:
                return set(toks)
            return {f"{toks[i]}_{toks[i+1]}_{toks[i+2]}" for i in range(len(toks) - 2)}

        tri_a = get_trigrams(tokens_a)
        tri_b = get_trigrams(tokens_b)

        intersection = tri_a.intersection(tri_b)
        union = tri_a.union(tri_b)

        return round(len(intersection) / len(union), 4) if union else 0.0

    def compare_structures(self, code_a: str, code_b: str, language: str = "python") -> Dict[str, Any]:
        """Compares code structures and returns detailed AST metrics."""
        score = self.calculate_structural_similarity(code_a, code_b, language)
        sig_a = self.generate_ast_string(code_a, language)
        sig_b = self.generate_ast_string(code_b, language)
        return {
            "structural_similarity_score": score,
            "structural_match_percentage": round(score * 100, 2),
            "is_structural_match": score >= 0.75,
            "ast_signature_a": sig_a[:100] + "..." if len(sig_a) > 100 else sig_a,
            "ast_signature_b": sig_b[:100] + "..." if len(sig_b) > 100 else sig_b,
        }


# --- QUICK VERIFICATION TEST ---
if __name__ == "__main__":
    engine = ASTStructureEngine()

    # Student A code
    code_student_a = """
    def calculate_total(prices):
        sum_total = 0
        for p in prices:
            sum_total += p
        return sum_total
    """

    # Student B code (Renamed variables and completely changed naming style)
    code_student_b = """
    def compute_invoice_value(item_cost_array):
        x = 0
        for element in item_cost_array:
            x += element
        return x
    """

    ast_a = engine.generate_ast_string(code_student_a, "python")
    ast_b = engine.generate_ast_string(code_student_b, "python")

    print("--- AST Matching Verification ---")
    print(f"Student A Logic Signature: {ast_a[:60]}...")
    print(f"Student B Logic Signature: {ast_b[:60]}...")
    print(f"\nAre structural fingerprints identical?: {ast_a == ast_b}")
