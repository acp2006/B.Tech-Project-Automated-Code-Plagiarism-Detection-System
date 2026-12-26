import os
from typing import Any, Dict, List, Optional
from tree_sitter import Language, Parser

import tree_sitter_python
import tree_sitter_c
import tree_sitter_cpp
import tree_sitter_java
import tree_sitter_javascript

# Instantiate the languages using the dynamic libraries installed via pip
LANGUAGES = {
    "python": Language(tree_sitter_python.language()),
    "c": Language(tree_sitter_c.language()),
    "cpp": Language(tree_sitter_cpp.language()),
    "java": Language(tree_sitter_java.language()),
    "javascript": Language(tree_sitter_javascript.language()),
}

class CodeParser:
    @staticmethod
    def get_language_from_extension(filename: str) -> Optional[str]:
        ext = os.path.splitext(filename)[1].lower()
        if ext == ".py":
            return "python"
        elif ext == ".c":
            return "c"
        elif ext in [".cpp", ".cc", ".cxx", ".h", ".hpp"]:
            return "cpp"
        elif ext == ".java":
            return "java"
        elif ext in [".js", ".mjs", ".cjs"]:
            return "javascript"
        return None

    def __init__(self, language_name: str):
        if language_name not in LANGUAGES:
            raise ValueError(f"Unsupported language: {language_name}")
        self.language = LANGUAGES[language_name]
        self.parser = Parser(self.language)

    def parse_code(self, code: str) -> Dict[str, Any]:
        """Parses source code string and returns a simplified JSON AST representation."""
        tree = self.parser.parse(bytes(code, "utf8"))
        return self._node_to_dict(tree.root_node, code)

    def _node_to_dict(self, node: Any, source_code: str) -> Dict[str, Any]:
        # Extract text for terminal identifiers
        text = ""
        # Access start and end lines safely from point objects
        try:
            start_line = node.start_point[0] + 1
            end_line = node.end_point[0] + 1
        except (TypeError, IndexError):
            start_line = node.start_point.row + 1
            end_line = node.end_point.row + 1

        if len(node.children) == 0:
            try:
                # Get the raw code slice for this leaf node using UTF-8 byte offsets
                text = source_code.encode("utf-8")[node.start_byte:node.end_byte].decode("utf-8", errors="replace")
            except Exception:
                text = ""

        # Construct node representation
        node_dict = {
            "type": node.type,
            "start_line": start_line,
            "end_line": end_line,
            "start_byte": node.start_byte,
            "end_byte": node.end_byte,
            "text": text if node.type in ["identifier", "number", "string", "type_identifier"] else "",
            "children": [self._node_to_dict(child, source_code) for child in node.children]
        }
        return node_dict
