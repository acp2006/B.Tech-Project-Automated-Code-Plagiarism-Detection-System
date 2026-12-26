import os
import uuid
import zipfile
import tempfile
import shutil
from typing import List, Dict, Any
from app.modules.parser.language import LanguageDetector

class ZipExtractorEngine:
    """Decompresses student assignment ZIP archives, extracts individual source files, and builds submission inventories."""

    def __init__(self, target_base_dir: str):
        self.target_base_dir = target_base_dir
        os.makedirs(target_base_dir, exist_ok=True)

    def process_zip_archive(self, zip_path: str) -> List[Dict[str, Any]]:
        extracted_inventory = []

        with tempfile.TemporaryDirectory() as tmpdir:
            try:
                with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                    for member in zip_ref.infolist():
                        filename = os.path.basename(member.filename)
                        # Path traversal security protection
                        if not filename or member.filename.startswith("/") or ".." in member.filename:
                            continue
                        zip_ref.extract(member, tmpdir)
            except Exception as e:
                raise ValueError(f"Corrupt or invalid ZIP archive: {str(e)}")

            # Recursive traversal of extracted files
            for root, _, files in os.walk(tmpdir):
                for file in files:
                    file_path = os.path.join(root, file)
                    # Ignore OS metadata files
                    if "__MACOSX" in file_path or file.startswith("."):
                        continue

                    rel_path = os.path.relpath(file_path, tmpdir)
                    language = LanguageDetector.detect_language(file)

                    # Generate isolated sandbox file entry
                    file_id = uuid.uuid4().hex
                    dest_file_path = os.path.join(self.target_base_dir, f"{file_id}_{file}")
                    shutil.copy2(file_path, dest_file_path)

                    file_size = os.path.getsize(dest_file_path)

                    extracted_inventory.append({
                        "file_id": file_id,
                        "filename": file,
                        "relative_path": rel_path,
                        "destination_path": dest_file_path,
                        "language": language,
                        "file_size": file_size,
                        "is_supported": LanguageDetector.is_supported(file)
                    })

        return extracted_inventory
