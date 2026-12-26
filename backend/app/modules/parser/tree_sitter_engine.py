from typing import Any, Dict, Optional
from tree_sitter import Language, Parser

import tree_sitter_python
import tree_sitter_c
import tree_sitter_cpp
import tree_sitter_java
import tree_sitter_javascript

LANGUAGES = {
    "Python": Language(tree_sitter_python.language()),
    "C": Language(tree_sitter_c.language()),
    "C++": Language(tree_sitter_cpp.language()),
    "Java": Language(tree_sitter_java.language()),
    "JavaScript": Language(tree_sitter_javascript.language()),
}

class TreeSitterParserEngine:
    """Core AST Parser Engine leveraging Tree-sitter for multi-language AST extraction."""

    def __init__(self, language_name: str):
        if language_name not in LANGUAGES:
            raise ValueError(f"Language parser for '{language_name}' is not registered.")
        self.language_name = language_name
        self.language = LANGUAGES[language_name]
        self.parser = Parser(self.language)

    def parse(self, code: str) -> Dict[str, Any]:
        tree = self.parser.parse(bytes(code, "utf8"))
        return self._node_to_dict(tree.root_node, code)

    def _node_to_dict(self, node: Any, source_code: str) -> Dict[str, Any]:
        start_line = getattr(node.start_point, 'row', node.start_point[0]) + 1
        end_line = getattr(node.end_point, 'row', node.end_point[0]) + 1

        text = ""
        if len(node.children) == 0:
            try:
                # UTF-8 byte slicing to handle multi-byte Unicode strings
                text = source_code.encode("utf-8")[node.start_byte:node.end_byte].decode("utf-8", errors="replace")
            except Exception:
                text = ""

        return {
            "type": node.type,
            "start_line": start_line,
            "end_line": end_line,
            "start_byte": node.start_byte,
            "end_byte": node.end_byte,
            "text": text if node.type in ["identifier", "number", "string", "type_identifier"] else "",
            "children": [self._node_to_dict(child, source_code) for child in node.children]
        }
