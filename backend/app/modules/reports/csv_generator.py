import csv
import io
from typing import Any, Dict, List

class CSVBatchReportGenerator:
    """Generates flat CSV audit logs for university LMS integration (Canvas, Moodle, Blackboard)."""

    def generate_csv_batch_report(
        self,
        submissions: List[Dict[str, Any]],
        defects: List[Dict[str, Any]]
    ) -> io.StringIO:
        output = io.StringIO()
        writer = csv.writer(output)

        writer.writerow([
            "submission_id", "user_id", "filename", "language",
            "status", "created_at", "total_defects"
        ])

        # Map defect counts per submission
        defect_counts: Dict[str, int] = {}
        for d in defects:
            sub_id = str(d.get("submission_id", ""))
            defect_counts[sub_id] = defect_counts.get(sub_id, 0) + 1

        for sub in submissions:
            sub_id = str(sub.get("id", ""))
            writer.writerow([
                sub_id,
                str(sub.get("user_id", "")),
                str(sub.get("filename", "")),
                str(sub.get("language", "")),
                str(sub.get("status", "")),
                str(sub.get("created_at", "")),
                defect_counts.get(sub_id, 0)
            ])

        output.seek(0)
        return output
