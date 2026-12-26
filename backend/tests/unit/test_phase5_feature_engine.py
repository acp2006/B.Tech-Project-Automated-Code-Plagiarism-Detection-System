import pytest
from app.modules.parser.tree_sitter_engine import TreeSitterParserEngine
from app.modules.features.complexity_estimator import AlgorithmicComplexityEstimator
from app.modules.features.feature_extractor import ProgramDNAFeatureExtractor
from app.modules.features.vector_builder import NumericalVectorFingerprintBuilder
from app.modules.features.feature_service import FeatureExtractionEngineService

@pytest.fixture
def parser():
    return TreeSitterParserEngine("Python")

def test_algorithmic_complexity_estimator():
    estimator = AlgorithmicComplexityEstimator()
    res1 = estimator.estimate_complexity({}, max_loop_depth=1, has_recursion=False)
    assert res1["estimated_time_complexity"] == "O(N)"

    res2 = estimator.estimate_complexity({}, max_loop_depth=2, has_recursion=False)
    assert res2["estimated_time_complexity"] == "O(N^2)"

    res3 = estimator.estimate_complexity({}, max_loop_depth=1, has_recursion=True)
    assert res3["estimated_time_complexity"] == "O(2^N)"

def test_program_dna_feature_extractor(parser):
    code = """
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr
"""
    ast = parser.parse(code)
    extractor = ProgramDNAFeatureExtractor()

    metrics = {"number_of_functions": 1, "number_of_loops": 2, "number_of_conditions": 1, "lines_of_code": 8, "cyclomatic_complexity": 3}
    quality = {"maintainability_index": 82.0, "cognitive_complexity": 4, "quality_grade": "EXCELLENT", "defect_count": 0}

    dna = extractor.extract_program_dna(ast, code, metrics, quality)

    assert dna["performance_features"]["estimated_time_complexity"] == "O(N^2)"
    assert dna["structural_features"]["functions_count"] == 1
    assert dna["complexity_features"]["cyclomatic_complexity"] == 3

def test_numerical_vector_fingerprint_builder():
    builder = NumericalVectorFingerprintBuilder()
    dna = {
        "structural_features": {"functions_count": 2, "loops_count": 1, "conditions_count": 3, "max_nesting_depth": 4},
        "complexity_features": {"cyclomatic_complexity": 4, "avg_function_size": 12.5, "comment_ratio": 0.15, "cognitive_complexity": 5},
        "behavior_features": {"has_recursion": False, "call_sites_count": 6},
        "quality_features": {"maintainability_index": 88.5}
    }
    vec = builder.build_feature_vector(dna)

    assert len(vec) == 12
    assert vec[0] == 2.0  # Functions
    assert vec[1] == 1.0  # Loops
    assert vec[4] == 4.0  # Cyclomatic Complexity

def test_feature_extraction_engine_service(parser):
    code = "def add(a, b): return a + b"
    ast = parser.parse(code)
    service = FeatureExtractionEngineService()

    metrics = {"number_of_functions": 1, "number_of_loops": 0, "number_of_conditions": 0, "lines_of_code": 1, "cyclomatic_complexity": 1}
    quality = {"maintainability_index": 98.0, "cognitive_complexity": 0, "quality_grade": "EXCELLENT", "defect_count": 0}

    res = service.generate_feature_profile("sub_1", ast, code, metrics, quality)

    assert res["submission_id"] == "sub_1"
    assert len(res["feature_vector"]) == 12
    assert "program_dna" in res
