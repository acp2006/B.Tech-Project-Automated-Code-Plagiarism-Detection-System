from typing import Any, Dict, List, Set, Tuple

class NodeComparator:
    """Stage 2: Node Topology, AST Depth, and Node-Type Trigram Sequence Comparator."""

    def flatten_node_types(self, node: Dict[str, Any]) -> List[str]:
        types = [node.get("type", "")]
        for child in node.get("children", []):
            types.extend(self.flatten_node_types(child))
        return [t for t in types if t]

    def get_ngrams(self, sequence: List[str], n: int = 3) -> Set[Tuple[str, ...]]:
        if len(sequence) < n:
            return {tuple(sequence)} if sequence else set()
        return {tuple(sequence[i:i+n]) for i in range(len(sequence) - n + 1)}

    def calculate_jaccard(self, set_a: Set[Any], set_b: Set[Any]) -> float:
        if not set_a or not set_b:
            return 0.0
        intersection = len(set_a.intersection(set_b))
        union = len(set_a.union(set_b))
        return intersection / union if union > 0 else 0.0

    def compare_nodes(self, ast_a: Dict[str, Any], ast_b: Dict[str, Any]) -> Dict[str, Any]:
        types_a = self.flatten_node_types(ast_a)
        types_b = self.flatten_node_types(ast_b)

        ngrams_a = self.get_ngrams(types_a, n=3)
        ngrams_b = self.get_ngrams(types_b, n=3)

        trigram_jaccard = self.calculate_jaccard(ngrams_a, ngrams_b)

        # Compare tree total node count ratio
        len_a = len(types_a)
        len_b = len(types_b)
        node_count_ratio = min(len_a, len_b) / max(len_a, len_b) if max(len_a, len_b) > 0 else 0.0

        node_structure_score = (trigram_jaccard * 0.7) + (node_count_ratio * 0.3)

        return {
            "score": round(node_structure_score, 4),
            "trigram_jaccard": round(trigram_jaccard, 4),
            "total_nodes_a": len_a,
            "total_nodes_b": len_b
        }
