import pytest
from app.modules.parser.tree_sitter_engine import TreeSitterParserEngine
from app.modules.quality.cognitive_complexity import CognitiveComplexityEngine
from app.modules.quality.maintainability_index import MaintainabilityIndexEngine
from app.modules.quality.defect_visitor import DefectVisitorEngine
from app.modules.quality.quality_service import CodeQualityAuditorService

@pytest.fixture
def parser():
    return TreeSitterParserEngine("Python")

def test_cognitive_complexity_engine(parser):
    code = """
def process(data):
    if data:
        for x in data:
            if x > 10:
                print(x)
"""
    ast = parser.parse(code)
    engine = CognitiveComplexityEngine()
    res = engine.calculate_cognitive_complexity(ast)

    assert res["cognitive_complexity"] >= 4
    assert len(res["nesting_increments"]) >= 3

def test_maintainability_index_engine():
    engine = MaintainabilityIndexEngine()

    res_good = engine.calculate_maintainability_index(
        lines_of_code=20,
        cyclomatic_complexity=2,
        comment_ratio=0.25,
        total_nodes=50
    )
    assert 0.0 <= res_good["maintainability_index"] <= 100.0
    assert res_good["quality_grade"] in ["EXCELLENT", "GOOD", "MODERATE", "POOR"]

def test_defect_visitor_engine(parser):
    code = """
def unsafe_fn(user_input):
    eval(user_input)
"""
    ast = parser.parse(code)
    visitor = DefectVisitorEngine()
    defects = visitor.analyze_defects("f1", ast, code)

    assert len(defects) >= 1
    assert any(d["rule_id"] == "UNSAFE_EVAL_EXEC" for d in defects)

def test_code_quality_auditor_service(parser):
    code = """
def complex_calc(values):
    res = 0
    for v in values:
        if v > 0:
            if v % 2 == 0:
                res += v
    return res
"""
    ast = parser.parse(code)
    service = CodeQualityAuditorService()
    audit = service.audit_code_quality("f2", ast, code, total_nodes=60)

    assert audit["maintainability_index"] > 0
    assert audit["cognitive_complexity"] > 0
    assert "quality_grade" in audit
    assert "metrics" in audit
