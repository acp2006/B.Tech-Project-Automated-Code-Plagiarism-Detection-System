import pytest
from app.modules.parser.language import LanguageDetector
from app.modules.parser.tree_sitter_engine import TreeSitterParserEngine
from app.modules.normalizer.ast_normalizer import ASTNormalizerEngine
from app.modules.metrics.metrics_calculator import StructuralMetricsEngine

def test_language_detection():
    assert LanguageDetector.detect_language("solution.py") == "Python"
    assert LanguageDetector.detect_language("main.cpp") == "C++"
    assert LanguageDetector.detect_language("program.c") == "C"
    assert LanguageDetector.detect_language("Main.java") == "Java"
    assert LanguageDetector.detect_language("app.js") == "JavaScript"
    assert LanguageDetector.detect_language("Service.cs") == "C#"
    assert LanguageDetector.detect_language("server.go") == "Go"
    assert LanguageDetector.detect_language("data.csv") == "Unknown"

def test_tree_sitter_ast_compilation():
    code = """
def compute_sum(a, b):
    # Calculate sum
    result = a + b
    if result > 10:
        return result
    return 0
"""
    parser = TreeSitterParserEngine("Python")
    ast = parser.parse(code)
    assert ast is not None
    assert ast["type"] == "module"
    assert len(ast["children"]) > 0

def test_ast_normalization():
    code = "def add(x, y): return x + y"
    parser = TreeSitterParserEngine("Python")
    ast = parser.parse(code)
    
    normalizer = ASTNormalizerEngine()
    norm_ast = normalizer.normalize_ast(ast)
    
    assert norm_ast is not None
    # Check that identifiers x and y are converted to VAR_1 and VAR_2
    flattened_vars = []
    def collect_vars(node):
        if node.get("type") in ["identifier", "type_identifier"] and node.get("text"):
            flattened_vars.append(node["text"])
        for c in node.get("children", []):
            collect_vars(c)
    collect_vars(norm_ast)
    assert "VAR_1" in flattened_vars or "VAR_2" in flattened_vars

def test_structural_metrics_calculator():
    code = """
def calculate(n):
    total = 0
    for i in range(n):
        if i % 2 == 0:
            total += i
        else:
            total -= i
    return total
"""
    parser = TreeSitterParserEngine("Python")
    ast = parser.parse(code)
    
    metrics_calc = StructuralMetricsEngine()
    metrics = metrics_calc.calculate_metrics(ast, code)
    
    assert metrics["lines_of_code"] > 0
    assert metrics["number_of_functions"] == 1
    assert metrics["number_of_loops"] == 1
    assert metrics["number_of_conditions"] >= 1
    assert metrics["cyclomatic_complexity"] >= 3
    assert metrics["max_depth"] > 1
