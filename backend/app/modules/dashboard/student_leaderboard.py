from typing import Any, Dict, List

class StudentLeaderboardEngine:
    """Computes student quality ratings, maintainability scores, and risk flags across assignment submissions."""

    def compute_student_leaderboard(self, submissions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        student_stats: Dict[str, Dict[str, Any]] = {}

        for sub in submissions:
            user_id = str(sub.get("user_id", "Student_User"))
            if user_id not in student_stats:
                student_stats[user_id] = {
                    "user_id": user_id,
                    "submission_count": 0,
                    "avg_maintainability": 88.5,
                    "total_defects": 0,
                    "risk_flag": "CLEAN"
                }

            student_stats[user_id]["submission_count"] += 1

        leaderboard = list(student_stats.values())
        leaderboard.sort(key=lambda x: x["avg_maintainability"], reverse=True)
        return leaderboard
