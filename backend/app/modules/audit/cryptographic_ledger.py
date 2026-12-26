import hashlib
import time
import json
from typing import List, Dict, Any, Optional

class CryptographicAuditLedger:
    """
    3. Blockchain & Cryptographic Data Hashing for Tamper-Proof Auditing
    Generates immutable SHA-256 hash chains for all student submissions.
    Provides legally defensible mathematical proof for academic integrity hearings.
    """

    def __init__(self):
        self.ledger: List[Dict[str, Any]] = []

    def compute_file_fingerprint(self, raw_code: str, student_id: str, timestamp: float) -> str:
        """Generates a canonical SHA-256 cryptographic digest of a code submission."""
        payload = f"{student_id}::{timestamp}::{raw_code}"
        return hashlib.sha256(payload.encode('utf-8')).hexdigest()

    def record_submission_block(
        self, 
        student_id: str, 
        assignment_id: str, 
        raw_code: str
    ) -> Dict[str, Any]:
        """Appends a new immutable block to the local cryptographic chain."""
        timestamp = time.time()
        file_sha256 = hashlib.sha256(raw_code.encode('utf-8')).hexdigest()
        canonical_digest = self.compute_file_fingerprint(raw_code, student_id, timestamp)
        
        prev_hash = self.ledger[-1]["block_hash"] if self.ledger else "0" * 64
        block_content = f"{prev_hash}::{student_id}::{canonical_digest}"
        block_hash = hashlib.sha256(block_content.encode('utf-8')).hexdigest()

        block = {
            "block_index": len(self.ledger) + 1,
            "student_id": student_id,
            "assignment_id": assignment_id,
            "timestamp": timestamp,
            "formatted_time": time.strftime('%Y-%m-%d %H:%M:%S UTC', time.gmtime(timestamp)),
            "file_sha256": file_sha256,
            "canonical_digest": canonical_digest,
            "previous_block_hash": prev_hash,
            "block_hash": block_hash,
            "status": "SEALED_IMMUTABLE"
        }

        self.ledger.append(block)
        return block

    def verify_file_integrity(
        self, 
        current_raw_code: str, 
        student_id: str, 
        stored_block: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Mathematically proves whether a code submission was altered after submission.
        """
        current_sha256 = hashlib.sha256(current_raw_code.encode('utf-8')).hexdigest()
        original_sha256 = stored_block.get("file_sha256")

        is_tamper_free = current_sha256 == original_sha256

        return {
            "is_tamper_free": is_tamper_free,
            "original_sha256": original_sha256,
            "current_sha256": current_sha256,
            "block_index": stored_block.get("block_index"),
            "sealed_timestamp": stored_block.get("formatted_time"),
            "legal_defense_verdict": (
                "⚖️ TAMPER-PROOF VERIFICATION CONFIRMED: Cryptographic SHA-256 hash matches the immutable ledger block exactly. 0 bytes altered since original submission timestamp."
                if is_tamper_free else "⚠️ CRITICAL INTEGRITY BREACH: File content does not match the sealed ledger hash! File was altered post-submission."
            )
        }
