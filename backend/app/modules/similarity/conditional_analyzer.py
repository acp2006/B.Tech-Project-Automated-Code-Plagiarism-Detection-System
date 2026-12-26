from typing import Any, Dict, List

class ConditionalAnalyzer:
    """Stage 5: Conditional Branching Engine comparing if, else, switch, case, and ternary structures."""

    def extract_conditionals(self, ast: Dict[str, Any]) -> List[Dict[str, Any]]:
        conditionals = []

        def traverse(node: Dict[str, Any]):
            node_type = node.get("type", "")
            start_line = node.get("start_line", 1)
            end_line = node.get("end_line", 1)

            if node_type in ["if_statement", "switch_statement", "conditional_expression", "elif_clause"]:
                conditionals.append({
                    "type": node_type,
                    "start_line": start_line,
                    "end_line": end_line
                })

            for child in node.get("children", []):
                traverse(child)

        traverse(ast)
        return conditionals

    def compare_conditionals(self, ast_a: Dict[str, Any], ast_b: Dict[str, Any]) -> Dict[str, Any]:
        conds_a = self.extract_conditionals(ast_a)
        conds_b = self.extract_conditionals(ast_b)

        matched_conditionals = []
        if conds_a and conds_b:
            for c_a in conds_a:
                for c_b in conds_b:
                    if c_a["type"] == c_b["type"]:
                        matched_conditionals.append({
                            "cond_a_lines": f"{c_a['start_line']}-{c_a['end_line']}",
                            "cond_b_lines": f"{c_b['start_line']}-{c_b['end_line']}",
                            "type": c_a["type"]
                        })
                        break

        max_conds = max(len(conds_a), len(conds_b))
        cond_score = len(matched_conditionals) / max_conds if max_conds > 0 else 1.0

        return {
            "score": round(cond_score, 4),
            "conds_a_count": len(conds_a),
            "conds_b_count": len(conds_b),
            "matched_conditionals": matched_conditionals
        }
