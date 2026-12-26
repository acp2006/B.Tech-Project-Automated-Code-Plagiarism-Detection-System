from typing import Any, Dict

class StructuralMetricsEngine:
    """Calculates 10 structural code metrics (LOC, Cyclomatic Complexity, Max Depth, Loops, Conditions, Returns, etc.)."""

    def calculate_metrics(self, ast: Dict[str, Any], code_content: str) -> Dict[str, Any]:
        lines = [line.strip() for line in code_content.splitlines() if line.strip()]
        loc = len(lines)
        
        # Calculate comment lines
        comment_lines = sum(1 for line in lines if line.startswith("#") or line.startswith("//") or line.startswith("/*"))
        comment_ratio = round(comment_lines / loc, 4) if loc > 0 else 0.0

        num_functions = 0
        num_classes = 0
        num_loops = 0
        num_conditions = 0
        num_returns = 0
        max_depth = 0

        function_lines_total = 0

        def traverse(node: Dict[str, Any], depth: int = 1):
            nonlocal num_functions, num_classes, num_loops, num_conditions, num_returns, max_depth, function_lines_total
            if depth > max_depth:
                max_depth = depth

            node_type = node.get("type", "")

            if node_type in ["function_definition", "method_declaration", "function_declaration", "arrow_function"]:
                num_functions += 1
                length = node.get("end_line", 1) - node.get("start_line", 1) + 1
                function_lines_total += max(1, length)

            elif node_type in ["class_specifier", "class_declaration", "class_definition"]:
                num_classes += 1

            elif node_type in ["for_statement", "while_statement", "for_in_statement", "do_statement"]:
                num_loops += 1

            elif node_type in ["if_statement", "switch_statement", "conditional_expression", "elif_clause"]:
                num_conditions += 1

            elif node_type in ["return_statement"]:
                num_returns += 1

            for child in node.get("children", []):
                traverse(child, depth + 1)

        traverse(ast)

        cyclomatic_complexity = 1 + num_conditions + num_loops
        avg_function_size = round(function_lines_total / num_functions, 2) if num_functions > 0 else 0.0

        return {
            "lines_of_code": loc,
            "number_of_functions": num_functions,
            "number_of_classes": num_classes,
            "max_depth": max_depth,
            "number_of_loops": num_loops,
            "number_of_conditions": num_conditions,
            "number_of_returns": num_returns,
            "cyclomatic_complexity": cyclomatic_complexity,
            "comment_ratio": comment_ratio,
            "avg_function_size": avg_function_size
        }
