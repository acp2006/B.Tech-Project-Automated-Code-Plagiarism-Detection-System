from typing import Any, Dict, List, Optional

class ContextAwarePromptBuilder:
    """Builds structured LLM prompts containing source code, static metrics, and AST defect items."""

    def build_prompt(
        self,
        code_content: str,
        language: str,
        metrics: Optional[Dict[str, Any]] = None,
        defects: Optional[List[Dict[str, Any]]] = None,
        quality: Optional[Dict[str, Any]] = None
    ) -> str:
        metrics_info = ""
        if metrics:
            metrics_info = f"""
            Static Metrics:
            - Lines of Code: {metrics.get('lines_of_code', 'N/A')}
            - Cyclomatic Complexity: {metrics.get('cyclomatic_complexity', 'N/A')}
            - Number of Functions: {metrics.get('number_of_functions', 'N/A')}
            - Number of Loops: {metrics.get('number_of_loops', 'N/A')}
            """

        quality_info = ""
        if quality:
            quality_info = f"""
            Quality Assessment:
            - Maintainability Index: {quality.get('maintainability_index', 'N/A')}/100 ({quality.get('quality_grade', 'N/A')})
            - Cognitive Complexity: {quality.get('cognitive_complexity', 'N/A')}
            """

        defects_info = ""
        if defects and len(defects) > 0:
            defects_info = "Detected Code Defect Items:\n"
            for d in defects[:5]:
                defects_info += f"- Line {d.get('line_number', '?')} [{d.get('severity', 'LOW')}]: {d.get('description', '')}\n"

        prompt = f"""
        You are a Senior Technical Coach and Code Reviewer.
        Analyze the following student {language} source code submission.

        {metrics_info}
        {quality_info}
        {defects_info}

        Student Code:
        ---
        {code_content}
        ---

        Return your analysis formatted strictly as a JSON object with this exact structure:
        {{
            "summary": "A 2-3 sentence technical summary of the code, its approach, and structural integrity.",
            "ai_generation_likelihood": "HIGH, MEDIUM, or LOW based on ChatGPT / LLM structural coding signatures, comment patterns, and stereotyped idioms.",
            "ai_generation_reason": "Detailed explanation of any detected AI-generated code patterns or LLM signatures.",
            "design_smells": [
                {{
                    "smell": "Name of Code Smell (e.g. Tight Coupling, High Cyclomatic Branching, AI Boilerplate Pattern)",
                    "reason": "Pedagogical explanation of why this is a smell and how it affects code quality."
                }}
            ],
            "refactoring_tips": [
                {{
                    "tip": "Short title of advice (e.g. Extract Branching into Strategy Pattern)",
                    "action": "Instructions showing the student how to implement this improvement."
                }}
            ]
        }}
        """
        return prompt
