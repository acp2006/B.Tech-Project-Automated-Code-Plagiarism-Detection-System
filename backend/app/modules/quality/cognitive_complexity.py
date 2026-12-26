from typing import Any, Dict

class CognitiveComplexityEngine:
    """Calculates human Cognitive Complexity score by analyzing nesting levels, control flow breaks, and recursion."""

    def calculate_cognitive_complexity(self, ast: Dict[str, Any]) -> Dict[str, Any]:
        complexity_score = 0
        nesting_increments = []

        def traverse(node: Dict[str, Any], nesting_level: int = 0):
            nonlocal complexity_score
            node_type = node.get("type", "")
            start_line = node.get("start_line", 1)

            # Control structures that increment complexity AND increase nesting
            is_nesting_structure = node_type in [
                "if_statement", "elif_clause", "switch_statement", "case_statement",
                "for_statement", "while_statement", "do_statement", "try_statement", "catch_clause"
            ]

            # Binary logical operators (and, or, &&, ||) also increment complexity without nesting
            is_boolean_sequence = node_type in ["boolean_operator", "binary_expression"] and node.get("text") in ["and", "or", "&&", "||"]

            if is_nesting_structure:
                increment = 1 + nesting_level
                complexity_score += increment
                nesting_increments.append({
                    "type": node_type,
                    "line_number": start_line,
                    "nesting_level": nesting_level,
                    "score_added": increment
                })

            elif is_boolean_sequence:
                complexity_score += 1

            next_nesting = nesting_level + 1 if is_nesting_structure else nesting_level

            for child in node.get("children", []):
                traverse(child, next_nesting)

        traverse(ast)

        return {
            "cognitive_complexity": complexity_score,
            "nesting_increments": nesting_increments
        }
