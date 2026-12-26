import pytest
from app.modules.parser.tree_sitter_engine import TreeSitterParserEngine
from app.modules.normalizer.ast_normalizer import ASTNormalizerEngine
from app.modules.similarity.node_comparator import NodeComparator
from app.modules.similarity.function_matcher import FunctionMatcher
from app.modules.similarity.loop_analyzer import LoopAnalyzer
from app.modules.similarity.conditional_analyzer import ConditionalAnalyzer
from app.modules.similarity.call_graph_comparator import CallGraphComparator
from app.modules.similarity.scorer import ConfigurableScorer
from app.modules.similarity.comparison_service import StructuralSimilarityEngineService

@pytest.fixture
def parser():
    return TreeSitterParserEngine("Python")

@pytest.fixture
def normalizer():
    return ASTNormalizerEngine()

def test_node_comparator(parser, normalizer):
    code_a = "def process(items):\n  res = []\n  for x in items:\n    res.append(x)\n  return res"
    code_b = "def compute(data):\n  out = []\n  for item in data:\n    out.append(item)\n  return out"

    ast_a = normalizer.normalize_ast(parser.parse(code_a))
    ast_b = normalizer.normalize_ast(parser.parse(code_b))

    comp = NodeComparator()
    res = comp.compare_nodes(ast_a, ast_b)

    assert res["score"] > 0.8  # Identical logic structure should score > 80%
    assert res["total_nodes_a"] > 0
    assert res["total_nodes_b"] > 0

def test_function_matcher(parser, normalizer):
    code_a = "def fn1(): pass\ndef fn2(x): return x"
    code_b = "def func_a(): pass\ndef func_b(y): return y"

    ast_a = normalizer.normalize_ast(parser.parse(code_a))
    ast_b = normalizer.normalize_ast(parser.parse(code_b))

    matcher = FunctionMatcher()
    res = matcher.compare_functions(ast_a, ast_b)

    assert res["score"] == 1.0
    assert len(res["matched_functions"]) == 2

def test_loop_analyzer(parser, normalizer):
    code_a = "for i in range(10):\n  for j in range(5):\n    print(i, j)"
    code_b = "for a in range(10):\n  for b in range(5):\n    print(a, b)"

    ast_a = normalizer.normalize_ast(parser.parse(code_a))
    ast_b = normalizer.normalize_ast(parser.parse(code_b))

    analyzer = LoopAnalyzer()
    res = analyzer.compare_loops(ast_a, ast_b)

    assert res["score"] == 1.0
    assert len(res["matched_loops"]) == 2

def test_conditional_analyzer(parser, normalizer):
    code_a = "if val > 10:\n  x = 1\nelif val > 5:\n  x = 2\nelse:\n  x = 0"
    code_b = "if num > 10:\n  y = 1\nelif num > 5:\n  y = 2\nelse:\n  y = 0"

    ast_a = normalizer.normalize_ast(parser.parse(code_a))
    ast_b = normalizer.normalize_ast(parser.parse(code_b))

    analyzer = ConditionalAnalyzer()
    res = analyzer.compare_conditionals(ast_a, ast_b)

    assert res["score"] == 1.0
    assert len(res["matched_conditionals"]) > 0

def test_call_graph_comparator(parser, normalizer):
    code_a = "print(len([1, 2, 3]))"
    code_b = "print(len([4, 5, 6]))"

    ast_a = normalizer.normalize_ast(parser.parse(code_a))
    ast_b = normalizer.normalize_ast(parser.parse(code_b))

    comparator = CallGraphComparator()
    res = comparator.compare_call_graphs(ast_a, ast_b)

    assert res["score"] == 1.0
    assert res["matched_calls_count"] > 0

def test_configurable_scorer_and_confidence():
    scorer = ConfigurableScorer()

    high_score = scorer.calculate_total_score(0.9, 0.9, 0.9, 0.9, 0.9)
    assert high_score > 0.8
    assert scorer.classify_confidence(high_score) == "VERY_HIGH"

    med_score = scorer.calculate_total_score(0.5, 0.5, 0.5, 0.5, 0.5)
    assert 0.4 <= med_score <= 0.6
    assert scorer.classify_confidence(med_score) == "MEDIUM"

    low_score = scorer.calculate_total_score(0.2, 0.2, 0.2, 0.2, 0.2)
    assert low_score < 0.4
    assert scorer.classify_confidence(low_score) == "LOW"

def test_structural_similarity_engine_service(parser, normalizer):
    code_a = """
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr
"""
    code_b = """
def sort_array(numbers):
    length = len(numbers)
    for idx1 in range(length):
        for idx2 in range(0, length-idx1-1):
            if numbers[idx2] > numbers[idx2+1]:
                numbers[idx2], numbers[idx2+1] = numbers[idx2+1], numbers[idx2]
    return numbers
"""
    ast_a = normalizer.normalize_ast(parser.parse(code_a))
    ast_b = normalizer.normalize_ast(parser.parse(code_b))

    service = StructuralSimilarityEngineService()
    comparison = service.compare_submissions("sub_a", ast_a, "sub_b", ast_b)

    assert comparison["similarity_score"] >= 0.8
    assert comparison["confidence_level"] in ["VERY_HIGH", "HIGH"]
    assert "matched_functions" in comparison["matched_components"]
    assert "matched_loops" in comparison["matched_components"]
    assert "matched_conditionals" in comparison["matched_components"]
