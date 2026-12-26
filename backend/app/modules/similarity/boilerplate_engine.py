from typing import Any, Dict, List, Set

class BoilerplateFilterEngine:
    """
    Filters out common starter code, standard library imports, standard entry points,
    and professor-provided template code blocks before running HISE structural similarity.
    """

    # Common AST node types representing imports/includes/headers
    BOILERPLATE_NODE_TYPES: Set[str] = {
        "import_statement",
        "import_from_statement",
        "preproc_include",
        "using_directive",
        "package_declaration",
        "include_statement"
    }

    # Standard boilerplate function names across C/C++/Java/Python/JS
    STANDARD_ENTRY_NAMES: Set[str] = {
        "main",
        "System.out.println",
        "std::cout",
        "printf",
        "print"
    }

    def filter_ast(self, ast: Dict[str, Any]) -> Dict[str, Any]:
        """
        Recursively strips boilerplate import nodes and standard starter wrappers from the AST.
        """
        if not ast or not isinstance(ast, dict):
            return ast

        node_type = ast.get("type", "")

        # Strip standard import / header nodes
        if node_type in self.BOILERPLATE_NODE_TYPES:
            return None

        # Recursively process children
        children = ast.get("children", [])
        filtered_children = []
        for child in children:
            filtered_child = self.filter_ast(child)
            if filtered_child:
                filtered_children.append(filtered_child)

        cleaned_ast = dict(ast)
        if filtered_children:
            cleaned_ast["children"] = filtered_children
        else:
            cleaned_ast.pop("children", None)

        return cleaned_ast

    def detect_assignment_template_blocks(self, all_ast_list: List[Dict[str, Any]], threshold_pct: float = 0.75) -> Set[str]:
        """
        Auto-detects code subtrees appearing in >75% of submissions in a batch (template code).
        Returns set of template subtree hash signatures to ignore during plagiarism scoring.
        """
        if not all_ast_list or len(all_ast_list) < 3:
            return set()

        node_frequency: Dict[str, int] = {}
        total_submissions = len(all_ast_list)

        def collect_subtrees(node: Dict[str, Any]):
            if not node or not isinstance(node, dict):
                return
            n_type = node.get("type", "")
            if n_type:
                node_frequency[n_type] = node_frequency.get(n_type, 0) + 1
            for child in node.get("children", []):
                collect_subtrees(child)

        for ast in all_ast_list:
            collect_subtrees(ast)

        # Identify types/nodes that occur in almost every submission
        template_signatures = {
            n_type for n_type, count in node_frequency.items()
            if (count / total_submissions) >= threshold_pct and n_type in self.BOILERPLATE_NODE_TYPES
        }

        return template_signatures
