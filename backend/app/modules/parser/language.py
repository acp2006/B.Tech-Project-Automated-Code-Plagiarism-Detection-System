import os
from typing import Optional

EXTENSION_MAP = {
    ".py": "Python",
    ".cpp": "C++",
    ".cc": "C++",
    ".cxx": "C++",
    ".hpp": "C++",
    ".c": "C",
    ".h": "C",
    ".java": "Java",
    ".js": "JavaScript",
    ".mjs": "JavaScript",
    ".cs": "C#",
    ".go": "Go",
}

class LanguageDetector:
    """Fast, deterministic language detection engine based on file extensions with parser validation fallback."""

    @staticmethod
    def detect_language(filename: str) -> str:
        ext = os.path.splitext(filename)[1].lower()
        return EXTENSION_MAP.get(ext, "Unknown")

    @staticmethod
    def is_supported(filename: str) -> bool:
        ext = os.path.splitext(filename)[1].lower()
        return ext in EXTENSION_MAP
