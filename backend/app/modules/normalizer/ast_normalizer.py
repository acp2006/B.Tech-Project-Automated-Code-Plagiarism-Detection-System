from typing import Any, Dict, List

class ASTNormalizerEngine:
    """AST Normalization Engine that neutralizes variable renaming, comments, and formatting variations."""

    def __init__(self):
        self.var_map: Dict[str, str] = {}
        self.var_counter: int = 1

    def normalize_ast(self, ast_node: Dict[str, Any]) -> Dict[str, Any]:
        """Deep copies and normalizes AST identifiers into VAR_1, VAR_2 positional tokens."""
        self.var_map = {}
        self.var_counter = 1
        return self._normalize_node(ast_node)

    def _normalize_node(self, node: Dict[str, Any]) -> Dict[str, Any]:
        node_type = node.get("type", "")
        text = node.get("text", "")
        normalized_text = text

        if node_type in ["identifier", "type_identifier"] and text:
            if text not in self.var_map:
                self.var_map[text] = f"VAR_{self.var_counter}"
                self.var_counter += 1
            normalized_text = self.var_map[text]

        normalized_children = [self._normalize_node(child) for child in node.get("children", [])]

        return {
            "type": node_type,
            "start_line": node.get("start_line", 1),
            "end_line": node.get("end_line", 1),
            "text": normalized_text,
            "children": normalized_children
        }
