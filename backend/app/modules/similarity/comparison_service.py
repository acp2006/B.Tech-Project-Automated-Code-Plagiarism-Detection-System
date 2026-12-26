import uuid
from typing import Any, Dict, Optional
from app.modules.similarity.boilerplate_engine import BoilerplateFilterEngine
from app.modules.similarity.node_comparator import NodeComparator
from app.modules.similarity.function_matcher import FunctionMatcher
from app.modules.similarity.loop_analyzer import LoopAnalyzer
from app.modules.similarity.conditional_analyzer import ConditionalAnalyzer
from app.modules.similarity.call_graph_comparator import CallGraphComparator
from app.modules.similarity.scorer import ConfigurableScorer
from app.modules.similarity.winnowing_service import WinnowingEngine
from app.modules.ai_signals.codebert_vector_engine import CodeBERTSemanticEngine

class StructuralSimilarityEngineService:
    """
    Polyglot-Ready 3-Screen Industrial Plagiarism Engine Orchestrator
    - Screen 1: Textual Fingerprinting (Winnowing Algorithm)
    - Screen 2: Structural Logic Parsing (HISE 6-Layer AST & Control Flow)
    - Screen 3: Semantic AI Vector Extraction (CodeBERT 768-D Embeddings)
    """

    def __init__(self):
        self.boilerplate_filter = BoilerplateFilterEngine()
        self.node_comparator = NodeComparator()
        self.function_matcher = FunctionMatcher()
        self.loop_analyzer = LoopAnalyzer()
        self.conditional_analyzer = ConditionalAnalyzer()
        self.call_graph_comparator = CallGraphComparator()
        self.scorer = ConfigurableScorer()
        self.winnowing_engine = WinnowingEngine()
        self.semantic_engine = CodeBERTSemanticEngine()

    def compare_submissions(
        self,
        submission_a_id: str,
        ast_a: Dict[str, Any],
        submission_b_id: str,
        ast_b: Dict[str, Any],
        raw_code_a: Optional[str] = "",
        raw_code_b: Optional[str] = ""
    ) -> Dict[str, Any]:
        # Filter out common starter code / template imports before structural matching
        clean_ast_a = self.boilerplate_filter.filter_ast(ast_a) or ast_a
        clean_ast_b = self.boilerplate_filter.filter_ast(ast_b) or ast_b

        # SCREEN 1: Textual Fingerprinting (Winnowing Algorithm)
        winnowing_res = self.winnowing_engine.compute_similarity(raw_code_a or "", raw_code_b or "")

        # SCREEN 2: Structural Logic Parsing (HISE 6-Layer AST & Control Flow)
        node_res = self.node_comparator.compare_nodes(clean_ast_a, clean_ast_b)
        func_res = self.function_matcher.compare_functions(clean_ast_a, clean_ast_b)
        loop_res = self.loop_analyzer.compare_loops(clean_ast_a, clean_ast_b)
        cond_res = self.conditional_analyzer.compare_conditionals(clean_ast_a, clean_ast_b)
        call_res = self.call_graph_comparator.compare_call_graphs(ast_a, ast_b)

        # Combined Control Flow Score (average of loops and conditionals)
        control_flow_score = round((loop_res["score"] + cond_res["score"]) / 2, 4)
        complexity_score = node_res["trigram_jaccard"]

        # SCREEN 3: Semantic AI Vector Extraction (CodeBERT 768-D Embeddings)
        semantic_res = self.semantic_engine.analyze_semantic_match(raw_code_a or "", raw_code_b or "")

        # Multi-Screen Integrated Scoring
        total_score = self.scorer.calculate_total_score(
            node_score=node_res["score"],
            func_score=func_res["score"],
            control_score=control_flow_score,
            call_score=call_res["score"],
            complexity_score=complexity_score
        )

        confidence_level = self.scorer.classify_confidence(total_score)

        return {
            "comparison_id": uuid.uuid4().hex,
            "submission_a_id": submission_a_id,
            "submission_b_id": submission_b_id,
            "similarity_score": total_score,
            "confidence_level": confidence_level,
            "screens": {
                "screen_1_winnowing": winnowing_res,
                "screen_2_ast_structure": {
                    "node_score": node_res["score"],
                    "func_score": func_res["score"],
                    "control_flow_score": control_flow_score,
                    "call_graph_score": call_res["score"],
                    "complexity_score": complexity_score
                },
                "screen_3_semantic_codebert": semantic_res
            },
            "sub_scores": {
                "node_structure_score": node_res["score"],
                "function_match_score": func_res["score"],
                "control_flow_score": control_flow_score,
                "call_graph_score": call_res["score"],
                "complexity_score": complexity_score,
                "winnowing_score": winnowing_res["similarity_score"],
                "semantic_cosine_score": semantic_res["semantic_cosine_score"]
            },
            "matched_components": {
                "matched_functions": func_res["matched_functions"],
                "matched_loops": loop_res["matched_loops"],
                "matched_conditionals": cond_res["matched_conditionals"],
                "matched_calls_count": call_res["matched_calls_count"]
            },
            "explanation_data": {
                "nodes_a_count": node_res["total_nodes_a"],
                "nodes_b_count": node_res["total_nodes_b"],
                "trigram_jaccard": node_res["trigram_jaccard"],
                "functions_a_count": func_res["functions_a_count"],
                "functions_b_count": func_res["functions_b_count"],
                "loops_a_count": loop_res["loops_a_count"],
                "loops_b_count": loop_res["loops_b_count"],
                "conds_a_count": cond_res["conds_a_count"],
                "conds_b_count": cond_res["conds_b_count"],
                "winnowing_fingerprints_a": winnowing_res["total_fingerprints_a"],
                "winnowing_fingerprints_b": winnowing_res["total_fingerprints_b"],
                "codebert_vector_dim": semantic_res["vector_dimension"]
            }
        }
