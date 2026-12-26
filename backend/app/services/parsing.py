from typing import Any, Dict, List, Optional
from app.infrastructure.parser.core_parser import CodeParser

class ParsingService:
    def parse_and_normalize(self, code_content: str, filename: str) -> Dict[str, Any]:
        """Parses the code content and returns both raw and normalized AST representations."""
        language = CodeParser.get_language_from_extension(filename)
        if not language:
            raise ValueError(f"Unsupported file extension for parsing: {filename}")
        
        parser = CodeParser(language)
        ast_raw = parser.parse_code(code_content)
        
        # Sequential identifier mapping context for normalization
        identifier_map: Dict[str, str] = {}
        var_counter = 0

        def traverse_and_normalize(node: Dict[str, Any]) -> Optional[Dict[str, Any]]:
            nonlocal var_counter
            node_type = node["type"]
            
            # Filter out syntax noise and comments to focus on pure structural logic
            ignored_types = {
                "comment", "line_comment", "block_comment", 
                ",", ";", "(", ")", "{", "}", "[", "]"
            }
            if node_type in ignored_types:
                return None

            # Recursively normalize children
            normalized_children = []
            for child in node.get("children", []):
                norm_child = traverse_and_normalize(child)
                if norm_child:
                    normalized_children.append(norm_child)

            # Abstract variable and function identifier names (sequential variable naming)
            text = node.get("text", "")
            if node_type in ["identifier", "type_identifier"] and text:
                if text not in identifier_map:
                    identifier_map[text] = f"VAR_{var_counter}"
                    var_counter += 1
                text = identifier_map[text]

            return {
                "type": node_type,
                "text": text,
                "start_line": node.get("start_line"),
                "end_line": node.get("end_line"),
                "children": normalized_children
            }

        normalized_ast = traverse_and_normalize(ast_raw) or {}
        
        return {
            "language": language,
            "raw": ast_raw,
            "normalized": normalized_ast
        }
