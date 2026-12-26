import uuid
from typing import Any, Dict, List
from app.domain.models.models import Defect

class DefectDetectionService:
    def analyze_submission(self, submission_id: str, ast_raw: Dict[str, Any], code_content: str) -> List[Defect]:
        """Analyzes AST and source code to identify code smells, security risks, and complexity defects."""
        defects = []
        lines = code_content.splitlines()

        def get_snippet(start_line: int, end_line: int) -> str:
            try:
                # 1-indexed to 0-indexed translation
                return "\n".join(lines[max(0, start_line-1):min(len(lines), end_line)])
            except Exception:
                return ""

        def traverse(node: Dict[str, Any], current_loop_depth: int = 0):
            node_type = node.get("type", "")
            start_line = node.get("start_line", 1)
            end_line = node.get("end_line", start_line)
            text = node.get("text", "")

            # 1. Structural Loop Nesting Depth (Complexity Smell)
            is_loop = node_type in ["for_statement", "while_statement", "for_in_statement", "do_statement"]
            new_loop_depth = current_loop_depth + 1 if is_loop else current_loop_depth
            
            if is_loop and new_loop_depth > 2:
                defects.append(
                    Defect(
                        id=uuid.uuid4().hex,
                        submission_id=submission_id,
                        rule_id="DEEP_NESTED_LOOPS",
                        category="COMPLEXITY",
                        severity="MEDIUM",
                        line_number=start_line,
                        description=f"Deeply nested loop detected (nesting depth: {new_loop_depth}). High cognitive complexity makes code harder to test, maintain, and understand. Consider extracting internal loops into helper methods.",
                        code_snippet=get_snippet(start_line, end_line)[:200]
                    )
                )

            # 2. Long Functions / Large Modular Blocks (Maintainability Smell)
            is_function = node_type in ["function_definition", "method_declaration", "function_declaration", "arrow_function"]
            if is_function:
                length = end_line - start_line + 1
                if length > 50:
                    defects.append(
                        Defect(
                            id=uuid.uuid4().hex,
                            submission_id=submission_id,
                            rule_id="LONG_FUNCTION",
                            category="SMELL",
                            severity="LOW",
                            line_number=start_line,
                            description=f"Long function detected ({length} lines). Functions exceeding 50 lines violate the Single Responsibility Principle and are hard to read. Try refactoring and splitting this logic.",
                            code_snippet=get_snippet(start_line, min(start_line + 5, end_line))[:200]
                        )
                    )

            # 3. Security Vulnerabilities (eval, exec, unsafe C functions)
            if node_type in ["identifier", "type_identifier"] and text:
                unsafe_py_js = {"eval", "exec"}
                unsafe_c = {"strcpy", "strcat", "gets", "sprintf"}
                
                if text in unsafe_py_js:
                    defects.append(
                        Defect(
                            id=uuid.uuid4().hex,
                            submission_id=submission_id,
                            rule_id="UNSAFE_EVAL_EXEC",
                            category="SECURITY",
                            severity="HIGH",
                            line_number=start_line,
                            description=f"Critical Security Flaw: Dangerous usage of '{text}()' detected. This execution function compiles dynamic user input as code, exposing the application to Remote Code Execution (RCE) vulnerabilities.",
                            code_snippet=get_snippet(start_line, end_line)[:200]
                        )
                    )
                elif text in unsafe_c:
                    defects.append(
                        Defect(
                            id=uuid.uuid4().hex,
                            submission_id=submission_id,
                            rule_id="UNSAFE_C_STRING_FN",
                            category="SECURITY",
                            severity="HIGH",
                            line_number=start_line,
                            description=f"Security Smell: Unsafe string function '{text}()' detected. These C library calls do not perform bounds checking, exposing memory buffer overflows. Use safe boundary alternatives (e.g., strncpy, snprintf).",
                            code_snippet=get_snippet(start_line, end_line)[:200]
                        )
                    )

            # 4. Cyclomatic Complexity Smell (Excessive Conditionals in Function)
            if is_function:
                # Count nested if/else/switch statements inside this function
                branch_count = 0
                def count_branches(n: Dict[str, Any]):
                    nonlocal branch_count
                    if n.get("type") in ["if_statement", "elif_clause", "switch_statement", "case_statement", "conditional_expression"]:
                        branch_count += 1
                    for c in n.get("children", []):
                        count_branches(c)
                count_branches(node)
                if branch_count >= 5:
                    defects.append(
                        Defect(
                            id=uuid.uuid4().hex,
                            submission_id=submission_id,
                            rule_id="HIGH_CYCLOMATIC_COMPLEXITY",
                            category="COMPLEXITY",
                            severity="MEDIUM",
                            line_number=start_line,
                            description=f"High Cyclomatic Complexity Smell ({branch_count} decision branches in single function). Complex conditional trees increase cyclomatic paths, making unit testing difficult. Consider applying Strategy Pattern or Lookup Tables.",
                            code_snippet=get_snippet(start_line, min(start_line + 6, end_line))[:200]
                        )
                    )

            # Recurse down children
            for child in node.get("children", []):
                traverse(child, new_loop_depth)


        traverse(ast_raw)
        return defects
