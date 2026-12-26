from typing import Any, Dict, List

class LoopAnalyzer:
    """Stage 4: Loop Analysis Engine comparing for, while, do-while, nested loops, and recursion patterns."""

    def extract_loops(self, ast: Dict[str, Any]) -> List[Dict[str, Any]]:
        loops = []

        def traverse(node: Dict[str, Any], current_nesting: int = 0):
            node_type = node.get("type", "")
            start_line = node.get("start_line", 1)
            end_line = node.get("end_line", 1)

            is_loop = node_type in ["for_statement", "while_statement", "for_in_statement", "do_statement"]
            nesting = current_nesting + 1 if is_loop else current_nesting

            if is_loop:
                loops.append({
                    "type": node_type,
                    "start_line": start_line,
                    "end_line": end_line,
                    "nesting_level": nesting
                })

            for child in node.get("children", []):
                traverse(child, nesting)

        traverse(ast)
        return loops

    def compare_loops(self, ast_a: Dict[str, Any], ast_b: Dict[str, Any]) -> Dict[str, Any]:
        loops_a = self.extract_loops(ast_a)
        loops_b = self.extract_loops(ast_b)

        matched_loops = []
        if loops_a and loops_b:
            for l_a in loops_a:
                for l_b in loops_b:
                    if l_a["nesting_level"] == l_b["nesting_level"]:
                        matched_loops.append({
                            "loop_a_lines": f"{l_a['start_line']}-{l_a['end_line']}",
                            "loop_b_lines": f"{l_b['start_line']}-{l_b['end_line']}",
                            "nesting_level": l_a["nesting_level"]
                        })
                        break

        max_loops = max(len(loops_a), len(loops_b))
        loop_score = len(matched_loops) / max_loops if max_loops > 0 else 1.0

        return {
            "score": round(loop_score, 4),
            "loops_a_count": len(loops_a),
            "loops_b_count": len(loops_b),
            "matched_loops": matched_loops
        }
