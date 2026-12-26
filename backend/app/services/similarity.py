from typing import Any, Dict, List, Set, Tuple
import uuid
from app.domain.models.models import SimilarityResult

class SimilarityService:
    def flatten_node_types(self, node: Dict[str, Any]) -> List[str]:
        """Flattens the AST into a list of node types in preorder traversal."""
        types = [node.get("type", "")]
        for child in node.get("children", []):
            types.extend(self.flatten_node_types(child))
        return [t for t in types if t]

    def flatten_normalized_tokens(self, node: Dict[str, Any]) -> List[Tuple[str, int, int]]:
        """Flattens the AST into a list of (token_text, line_number, node_type) tuples."""
        tokens = []
        node_type = node.get("type", "")
        text = node.get("text", "")
        start_line = node.get("start_line", 0)
        
        # If it's a leaf node with text content, collect it as a token
        if not node.get("children") and text:
            tokens.append((text, start_line, node_type))
        else:
            # For non-leaf nodes, also include structural node types as structural tokens
            if node_type in ["for_statement", "while_statement", "if_statement", "function_definition"]:
                tokens.append((node_type, start_line, node_type))
            
            for child in node.get("children", []):
                tokens.extend(self.flatten_normalized_tokens(child))
        return tokens

    def get_ngrams(self, sequence: List[str], n: int = 3) -> Set[Tuple[str, ...]]:
        """Generates n-grams from a flat sequence of strings."""
        if len(sequence) < n:
            return {tuple(sequence)}
        return {tuple(sequence[i:i+n]) for i in range(len(sequence) - n + 1)}

    def calculate_jaccard(self, set_a: Set[Any], set_b: Set[Any]) -> float:
        """Calculates Jaccard similarity between two sets."""
        if not set_a or not set_b:
            return 0.0
        intersection = len(set_a.intersection(set_b))
        union = len(set_a.union(set_b))
        return intersection / union

    def compare_submissions(
        self, submission_a_id: str, ast_a: Dict[str, Any],
        submission_b_id: str, ast_b: Dict[str, Any]
    ) -> SimilarityResult:
        """Compares two submissions and returns structural and token similarity metrics."""
        # 1. Structural comparison using Node Type Trigrams
        types_a = self.flatten_node_types(ast_a)
        types_b = self.flatten_node_types(ast_b)
        
        ngrams_a = self.get_ngrams(types_a, n=3)
        ngrams_b = self.get_ngrams(types_b, n=3)
        
        ast_similarity = self.calculate_jaccard(ngrams_a, ngrams_b)

        # 2. Token comparison using flattened normalized identifier tokens
        tokens_a_raw = self.flatten_normalized_tokens(ast_a)
        tokens_b_raw = self.flatten_normalized_tokens(ast_b)
        
        tokens_a = {t[0] for t in tokens_a_raw}
        tokens_b = {t[0] for t in tokens_b_raw}
        
        tokens_similarity = self.calculate_jaccard(tokens_a, tokens_b)

        # 3. Combined score (weighted average: structure carries more weight for logic plagiarism)
        total_similarity = (ast_similarity * 0.6) + (tokens_similarity * 0.4)

        # 4. Extract matching block locations (rough heuristics for visual feedback)
        match_locations = []
        # Find which token bigrams are shared to highlight similarities
        bigrams_a = [((tokens_a_raw[i][0], tokens_a_raw[i+1][0]), tokens_a_raw[i][1]) 
                     for i in range(len(tokens_a_raw) - 1)]
        bigrams_b_set = { (tokens_b_raw[j][0], tokens_b_raw[j+1][0]) 
                          for j in range(len(tokens_b_raw) - 1) }

        # Group matching lines
        matching_lines = set()
        for bigram, line in bigrams_a:
            if bigram in bigrams_b_set:
                matching_lines.add(line)

        # Merge consecutive lines into blocks
        sorted_lines = sorted(list(matching_lines))
        if sorted_lines:
            start = sorted_lines[0]
            prev = sorted_lines[0]
            for line in sorted_lines[1:]:
                if line - prev > 2:  # allow small gaps
                    match_locations.append({"start_line": start, "end_line": prev})
                    start = line
                prev = line
            match_locations.append({"start_line": start, "end_line": prev})

        return SimilarityResult(
            id=uuid.uuid4().hex,
            submission_a_id=submission_a_id,
            submission_b_id=submission_b_id,
            tokens_similarity=round(tokens_similarity, 4),
            ast_similarity=round(ast_similarity, 4),
            total_similarity=round(total_similarity, 4),
            match_locations=match_locations
        )
