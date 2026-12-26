def generate_plain_language_summary(
    student_id: str, 
    matched_id: str, 
    winnowing_score: float, 
    ast_match: bool, 
    ai_score: float
) -> str:
    """
    Converts advanced raw algorithmic calculations into human sentences 
    so that institutional administrators can act with complete clarity.
    """
    # Case 1: Pure Verbatim Text Stealing
    if winnowing_score > 0.85:
        return (
            f"CRITICAL ALERT: Student '{student_id}' has an exact copy-paste overlap of "
            f"{round(winnowing_score * 100, 1)}% with student '{matched_id}'. "
            f"They preserved identical file spaces, characters, and structural phrasing."
        )

    # Case 2: Intentional Structural Obfuscation (Variable Name Renaming)
    if ast_match and winnowing_score < 0.40:
        return (
            f"HIGH WARNING: Student '{student_id}' modified the names of variables, loops, "
            f"or labels to evade tracking, but their inner algorithmic code logic tree is a "
            f"100% exact architectural duplicate of student '{matched_id}'."
        )

    # Case 3: AI-Generated Content / Paraphrased Prompting
    if ai_score > 0.90:
        return (
            f"AI INFLUENCE DETECTED: CodeBERT semantic screening tracked a {round(ai_score * 100, 1)}% "
            f"conceptual map match with '{matched_id}'. This indicates both scripts were highly "
            f"likely compiled from the same external AI chat prompt instructions (e.g., ChatGPT)."
        )

    if winnowing_score > 0.60 or ai_score > 0.70:
        return (
            f"MODERATE SIMILARITY: Student '{student_id}' shares noticeable code blocks and "
            f"patterns with '{matched_id}' (Lexical: {round(winnowing_score * 100, 1)}%, "
            f"Semantic: {round(ai_score * 100, 1)}%). Recommended for manual educator review."
        )

    return f"Normal Baseline Verification. No explicit collusion actions tracked between {student_id} and {matched_id}."
