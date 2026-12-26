import uuid
from typing import Any, Dict
from app.modules.quality.cognitive_complexity import CognitiveComplexityEngine
from app.modules.quality.maintainability_index import MaintainabilityIndexEngine
from app.modules.quality.defect_visitor import DefectVisitorEngine
from app.modules.metrics.metrics_calculator import StructuralMetricsEngine

class CodeQualityAuditorService:
    """Orchestrator for Cognitive Complexity, Maintainability Index, and AST Defect Visitor Engine."""

    def __init__(self):
        self.cognitive_engine = CognitiveComplexityEngine()
        self.maintainability_engine = MaintainabilityIndexEngine()
        self.defect_visitor = DefectVisitorEngine()
        self.metrics_engine = StructuralMetricsEngine()

    def audit_code_quality(
        self,
        file_id: str,
        raw_ast: Dict[str, Any],
        code_content: str,
        total_nodes: int = 100
    ) -> Dict[str, Any]:
        # 1. Structural metrics calculation
        metrics = self.metrics_engine.calculate_metrics(raw_ast, code_content)

        # 2. Cognitive complexity calculation
        cognitive_res = self.cognitive_engine.calculate_cognitive_complexity(raw_ast)

        # 3. Maintainability index calculation
        mi_res = self.maintainability_engine.calculate_maintainability_index(
            lines_of_code=metrics["lines_of_code"],
            cyclomatic_complexity=metrics["cyclomatic_complexity"],
            comment_ratio=metrics["comment_ratio"],
            total_nodes=total_nodes
        )

        # 4. AST defect visitor analysis
        defects = self.defect_visitor.analyze_defects(file_id, raw_ast, code_content)

        return {
            "audit_id": uuid.uuid4().hex,
            "file_id": file_id,
            "maintainability_index": mi_res["maintainability_index"],
            "quality_grade": mi_res["quality_grade"],
            "cognitive_complexity": cognitive_res["cognitive_complexity"],
            "defect_count": len(defects),
            "metrics": metrics,
            "defects": defects,
            "cognitive_nesting_details": cognitive_res["nesting_increments"]
        }
