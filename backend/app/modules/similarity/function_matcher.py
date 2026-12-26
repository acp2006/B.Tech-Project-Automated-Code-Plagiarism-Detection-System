from typing import Any, Dict, List

class FunctionMatcher:
    """Stage 3: Component Matcher for Functions, Methods, Classes, and Constructors."""

    def extract_functions_and_classes(self, ast: Dict[str, Any]) -> Dict[str, List[Dict[str, Any]]]:
        functions = []
        classes = []

        def traverse(node: Dict[str, Any]):
            node_type = node.get("type", "")
            start_line = node.get("start_line", 1)
            end_line = node.get("end_line", 1)

            if node_type in ["function_definition", "method_declaration", "function_declaration", "arrow_function"]:
                child_types = [c.get("type", "") for c in node.get("children", [])]
                functions.append({
                    "type": node_type,
                    "start_line": start_line,
                    "end_line": end_line,
                    "length": max(1, end_line - start_line + 1),
                    "child_structure": child_types
                })

            elif node_type in ["class_specifier", "class_declaration", "class_definition"]:
                classes.append({
                    "type": node_type,
                    "start_line": start_line,
                    "end_line": end_line,
                    "length": max(1, end_line - start_line + 1)
                })

            for child in node.get("children", []):
                traverse(child)

        traverse(ast)
        return {"functions": functions, "classes": classes}

    def compare_functions(self, ast_a: Dict[str, Any], ast_b: Dict[str, Any]) -> Dict[str, Any]:
        comp_a = self.extract_functions_and_classes(ast_a)
        comp_b = self.extract_functions_and_classes(ast_b)

        funcs_a = comp_a["functions"]
        funcs_b = comp_b["functions"]

        matched_functions = []
        matched_classes = []

        # Function matching heuristic
        if funcs_a and funcs_b:
            for f_a in funcs_a:
                for f_b in funcs_b:
                    # Match if structural length is close (within 3 lines)
                    if abs(f_a["length"] - f_b["length"]) <= 3:
                        matched_functions.append({
                            "func_a_lines": f"{f_a['start_line']}-{f_a['end_line']}",
                            "func_b_lines": f"{f_b['start_line']}-{f_b['end_line']}",
                            "length_delta": abs(f_a["length"] - f_b["length"])
                        })
                        break

        # Calculate function match ratio
        max_funcs = max(len(funcs_a), len(funcs_b))
        func_match_score = len(matched_functions) / max_funcs if max_funcs > 0 else 1.0

        return {
            "score": round(func_match_score, 4),
            "functions_a_count": len(funcs_a),
            "functions_b_count": len(funcs_b),
            "matched_functions": matched_functions,
            "classes_a_count": len(comp_a["classes"]),
            "classes_b_count": len(comp_b["classes"])
        }
