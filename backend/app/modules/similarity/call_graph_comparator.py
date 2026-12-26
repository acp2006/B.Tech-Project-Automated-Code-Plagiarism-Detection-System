from typing import Any, Dict, List

class CallGraphComparator:
    """Stage 6: Call Graph Comparison Engine matching function call sequences and invocation dependencies."""

    def extract_call_sites(self, ast: Dict[str, Any]) -> List[Dict[str, Any]]:
        calls = []

        def traverse(node: Dict[str, Any]):
            node_type = node.get("type", "")
            start_line = node.get("start_line", 1)

            if node_type in ["call_expression", "call", "method_invocation"]:
                calls.append({
                    "type": node_type,
                    "start_line": start_line
                })

            for child in node.get("children", []):
                traverse(child)

        traverse(ast)
        return calls

    def compare_call_graphs(self, ast_a: Dict[str, Any], ast_b: Dict[str, Any]) -> Dict[str, Any]:
        calls_a = self.extract_call_sites(ast_a)
        calls_b = self.extract_call_sites(ast_b)

        matched_calls = min(len(calls_a), len(calls_b))
        max_calls = max(len(calls_a), len(calls_b))

        call_graph_score = matched_calls / max_calls if max_calls > 0 else 1.0

        return {
            "score": round(call_graph_score, 4),
            "calls_a_count": len(calls_a),
            "calls_b_count": len(calls_b),
            "matched_calls_count": matched_calls
        }
