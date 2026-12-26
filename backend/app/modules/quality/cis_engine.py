from typing import Any, Dict

class CodeIntelligenceScoreEngine:
    """Calculates the 10-Factor Code Intelligence Score (CIS 0-100) across all software quality dimensions."""

    WEIGHTS = {
        "structural_quality": 0.20,
        "maintainability": 0.15,
        "readability": 0.10,
        "complexity": 0.15,
        "security": 0.10,
        "performance": 0.10,
        "code_smells": 0.10,
        "documentation": 0.05,
        "testability": 0.05,
        "plagiarism_risk": 0.10
    }

    def calculate_cis_score(
        self,
        ast_structure_score: float,
        mi_score: float,
        comment_ratio: float,
        cognitive_cc: int,
        defects_count: int,
        max_depth: int,
        hise_similarity_pct: float
    ) -> Dict[str, Any]:
        # 1. Individual Category Score Calculations (0-100)
        c_struct = min(100.0, round(ast_structure_score * 100.0, 1))
        c_maint = min(100.0, round(mi_score, 1))
        c_read = min(100.0, round(60.0 + (comment_ratio * 200.0), 1))
        
        # Complexity penalty
        c_comp = max(40.0, round(100.0 - (cognitive_cc * 4.0), 1))
        
        # Security penalty
        c_sec = 100.0 if defects_count == 0 else max(50.0, round(100.0 - (defects_count * 12.0), 1))
        
        # Performance rating from AST nesting depth
        c_perf = max(50.0, round(100.0 - ((max_depth - 1) * 10.0), 1))
        
        # Code smells penalty
        c_smells = max(50.0, round(100.0 - (defects_count * 8.0), 1))
        
        # Documentation & Testability
        c_doc = min(100.0, round(comment_ratio * 300.0, 1))
        c_test = min(100.0, round(c_maint * 0.9, 1))
        
        # Plagiarism Risk score (inverse of similarity)
        c_plag_risk = max(0.0, round(100.0 - hise_similarity_pct, 1))

        # 2. Weighted Overall Code Intelligence Score (CIS) Calculation
        cis_score = round(
            (c_struct * self.WEIGHTS["structural_quality"]) +
            (c_maint * self.WEIGHTS["maintainability"]) +
            (c_read * self.WEIGHTS["readability"]) +
            (c_comp * self.WEIGHTS["complexity"]) +
            (c_sec * self.WEIGHTS["security"]) +
            (c_perf * self.WEIGHTS["performance"]) +
            (c_smells * self.WEIGHTS["code_smells"]) +
            (c_doc * self.WEIGHTS["documentation"]) +
            (c_test * self.WEIGHTS["testability"]) +
            (c_plag_risk * self.WEIGHTS["plagiarism_risk"]),
            1
        )

        # 3. Categorical Rating Badges
        risk_tag = "Critical" if hise_similarity_pct >= 85.0 else "High" if hise_similarity_pct >= 70.0 else "Moderate" if hise_similarity_pct >= 40.0 else "Low"
        maint_tag = "Excellent" if c_maint >= 85.0 else "Good" if c_maint >= 70.0 else "Moderate"
        sec_tag = "Good" if c_sec >= 85.0 else "Moderate Risk"
        perf_tag = "Very Good" if c_perf >= 85.0 else "Good"

        rec_action = "Manual Faculty Review Required" if risk_tag in ["Critical", "High"] else "Standard Academic Clearance"

        return {
            "overall_cis_score": cis_score,
            "category_scores": {
                "structural_quality": c_struct,
                "maintainability": c_maint,
                "readability": c_read,
                "complexity": c_comp,
                "security": c_sec,
                "performance": c_perf,
                "code_smells": c_smells,
                "documentation": c_doc,
                "testability": c_test,
                "plagiarism_risk_score": c_plag_risk
            },
            "executive_verdict": {
                "plagiarism_risk": risk_tag,
                "maintainability": maint_tag,
                "security": sec_tag,
                "performance": perf_tag,
                "recommended_action": rec_action
            }
        }
