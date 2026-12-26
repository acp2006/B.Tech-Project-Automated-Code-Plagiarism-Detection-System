from typing import Dict, List, Set

# System Language Extensions Map
ALLOWED_EXTENSIONS: Dict[str, Set[str]] = {
    "python": {".py"},
    "c": {".c"},
    "cpp": {".cpp", ".cc", ".cxx", ".h", ".hpp"},
    "java": {".java"},
    "javascript": {".js", ".mjs", ".cjs"}
}

# Collect all allowed extension items as flat set
ALL_SUPPORTED_EXTENSIONS: Set[str] = {
    ext for extensions in ALLOWED_EXTENSIONS.values() for ext in extensions
}

# User Authorization Roles
ROLE_STUDENT: str = "STUDENT"
ROLE_FACULTY: str = "FACULTY"
ROLE_ADMIN: str = "ADMIN"

ALL_ROLES: List[str] = [ROLE_STUDENT, ROLE_FACULTY, ROLE_ADMIN]

# Quality Severity Levels
SEVERITY_LOW: str = "LOW"
SEVERITY_MEDIUM: str = "MEDIUM"
SEVERITY_HIGH: str = "HIGH"

# Core Defect Category Groupings
CAT_SMELL: str = "SMELL"
CAT_BUG: str = "BUG"
CAT_SECURITY: str = "SECURITY"
