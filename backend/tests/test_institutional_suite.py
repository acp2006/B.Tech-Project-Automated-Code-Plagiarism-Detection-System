import os
import sys

# Ensure backend root is in python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.core.winnowing import WinnowingEngine
from app.core.parser import ASTStructureEngine
from app.core.semantic import SemanticPlagiarismEngine
from app.core.summarizer import generate_plain_language_summary
from app.modules.similarity.cross_language_engine import GraphCodeBERTCrossLanguageEngine
from app.modules.telemetry.keystroke_analyzer import KeystrokeVelocityAnalyzer
from app.modules.audit.cryptographic_ledger import CryptographicAuditLedger
from app.modules.ai_signals.stylometry_engine import AICodeStylometryEngine

def test_winnowing_engine():
    engine = WinnowingEngine(k_gram_size=15, window_size=5)
    code_a = "def calculate_sum(a, b):\n    return a + b\n"
    code_b = "def calculate_sum(a, b):\n    return a + b\n"
    res = engine.compute_similarity(code_a, code_b)
    assert res["similarity_percentage"] > 90.0

def test_ast_engine():
    engine = ASTStructureEngine()
    code_a = "def add(x, y):\n    return x + y\n"
    code_b = "def compute(first_val, second_val):\n    return first_val + second_val\n"
    res = engine.compare_structures(code_a, code_b, "python")
    assert res["structural_match_percentage"] > 80.0

def test_semantic_engine():
    engine = SemanticPlagiarismEngine()
    code_a = "def get_max(arr):\n    m = arr[0]\n    for x in arr:\n        if x > m: m = x\n    return m"
    code_b = "def find_peak(nums):\n    res = nums[0]\n    for item in nums:\n        if item > res: res = item\n    return res"
    res = engine.compute_semantic_similarity(code_a, code_b)
    assert res["ai_semantic_similarity"] > 0.70

def test_cross_language_engine():
    engine = GraphCodeBERTCrossLanguageEngine()
    py_code = "def max_val(arr):\n    m = arr[0]\n    for x in arr:\n        if x > m: m = x\n    return m"
    java_code = "public int getMax(int[] arr) {\n    int m = arr[0];\n    for (int x : arr) {\n        if (x > m) m = x;\n    }\n    return m;\n}"
    res = engine.compare_cross_language(py_code, "python", java_code, "java")
    assert res["cross_language_similarity_score"] > 0.60

def test_keystroke_analyzer():
    analyzer = KeystrokeVelocityAnalyzer()
    telemetry = [
        {"timestamp": 1000.0, "char_count": 1},
        {"timestamp": 1000.02, "char_count": 250} # Paste burst injection
    ]
    res = analyzer.analyze_keystroke_stream(telemetry)
    assert res["paste_injection_detected"] is True

def test_cryptographic_ledger():
    ledger = CryptographicAuditLedger()
    block = ledger.record_submission_block("23BCT0070", "CSE3001", "print('hello world')")
    assert block["status"] == "SEALED_IMMUTABLE"
    verification = ledger.verify_file_integrity("print('hello world')", "23BCT0070", block)
    assert verification["is_tamper_free"] is True

def test_stylometry_engine():
    engine = AICodeStylometryEngine()
    ai_sample = 'def calculate_total_amount(order_items: list) -> float:\n    """Calculates order sum."""\n    return sum(item.price for item in order_items)'
    res = engine.analyze_stylometry(ai_sample, "python")
    assert "ai_propensity_percentage" in res

def test_plain_language_summary():
    summary = generate_plain_language_summary("StudentA", "StudentB", 0.92, True, 0.95)
    assert "CRITICAL ALERT" in summary

if __name__ == "__main__":
    test_winnowing_engine()
    test_ast_engine()
    test_semantic_engine()
    test_cross_language_engine()
    test_keystroke_analyzer()
    test_cryptographic_ledger()
    test_stylometry_engine()
    test_plain_language_summary()
    print("ALL INSTITUTIONAL SUITE TESTS PASSED 100%!")
