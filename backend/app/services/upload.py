import os
import uuid
import zipfile
import shutil
import tempfile
from typing import List, Optional, Dict, Any
from pypdf import PdfReader
import docx

from app.core.config import settings
from app.core.exceptions import BadRequestError
from app.domain.models.models import Submission, User
from app.infrastructure.repositories.submission_repository import SubmissionRepository
from app.infrastructure.parser.core_parser import CodeParser
from app.services.parsing import ParsingService

class UploadService:
    def __init__(self, db_session):
        self.repo = SubmissionRepository(db_session)
        self.parsing_service = ParsingService()

    def extract_text_from_pdf(self, file_path: str) -> str:
        """Extracts plain text contents from a PDF document."""
        try:
            reader = PdfReader(file_path)
            text = ""
            for page in reader.pages:
                t = page.extract_text()
                if t:
                    text += t + "\n"
            return text
        except Exception as e:
            raise BadRequestError(detail=f"Failed to read PDF: {str(e)}")

    def extract_text_from_docx(self, file_path: str) -> str:
        """Extracts plain text contents from a Microsoft Word DOCX document."""
        try:
            doc = docx.Document(file_path)
            text = [para.text for para in doc.paragraphs]
            return "\n".join(text)
        except Exception as e:
            raise BadRequestError(detail=f"Failed to read DOCX: {str(e)}")

    def extract_text_from_txt(self, file_path: str) -> str:
        """Extracts plain text contents from a plain text TXT document."""
        try:
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                return f.read()
        except Exception as e:
            raise BadRequestError(detail=f"Failed to read TXT: {str(e)}")

    async def sync_hise_comparisons(self):
        """Executes automatic pairwise HISE similarity analysis across all repository submissions and updates database records."""
        try:
            from app.modules.similarity.comparison_service import StructuralSimilarityEngineService
            from app.infrastructure.db.models import HISEComparisonDB
            from sqlalchemy.future import select
            
            sim_service = StructuralSimilarityEngineService()
            subs = await self.repo.list_all()

            for i in range(len(subs)):
                for j in range(i + 1, len(subs)):
                    sub_a = subs[i]
                    sub_b = subs[j]
                    if sub_a.ast_json and sub_b.ast_json:
                        comp_res = sim_service.compare_submissions(
                            submission_a_id=sub_a.id,
                            ast_a=sub_a.ast_json,
                            submission_b_id=sub_b.id,
                            ast_b=sub_b.ast_json
                        )
                        raw_score = comp_res.get("similarity_score", 0)
                        score = round(raw_score * 100, 1)
                        risk = "CRITICAL" if score >= 80.0 else ("HIGH" if score >= 60.0 else ("MODERATE" if score >= 35.0 else "LOW"))

                        comp_id = f"{sub_a.id}_{sub_b.id}"
                        res = await self.repo.db.execute(select(HISEComparisonDB).where(HISEComparisonDB.id == comp_id))
                        existing_rec = res.scalars().first()
                        if existing_rec:
                            existing_rec.final_score = score
                            existing_rec.risk_level = risk
                        else:
                            new_rec = HISEComparisonDB(
                                id=comp_id,
                                submission_a_id=sub_a.id,
                                submission_b_id=sub_b.id,
                                ast_score=comp_res.get("sub_scores", {}).get("node_structure_score", 0) * 100,
                                feature_score=comp_res.get("sub_scores", {}).get("complexity_score", 0) * 100,
                                control_score=comp_res.get("sub_scores", {}).get("control_flow_score", 0) * 100,
                                graph_score=comp_res.get("sub_scores", {}).get("call_graph_score", 0) * 100,
                                complexity_score=comp_res.get("sub_scores", {}).get("complexity_score", 0) * 100,
                                ai_score=score,
                                final_score=score,
                                confidence=comp_res.get("confidence_level", "HIGH"),
                                risk_level=risk
                            )
                            self.repo.db.add(new_rec)
            await self.repo.db.commit()
        except Exception as e:
            print("Auto HISE sync notice:", e)

    async def process_single_file(
        self, sub_id: str, filename: str, file_path: str, user: User
    ) -> Optional[Submission]:
        """Classifies and processes a single uploaded file (source code or description document)."""
        language = CodeParser.get_language_from_extension(filename)
        ext = os.path.splitext(filename)[1].lower()
        is_document = ext in [".pdf", ".docx", ".txt"]

        if not language and not is_document:
            return None

        ast_json = None
        status = "PENDING"

        if is_document:
            language = "text"
            status = "COMPLETED"
            if ext == ".pdf":
                extracted_text = self.extract_text_from_pdf(file_path)
            elif ext == ".docx":
                extracted_text = self.extract_text_from_docx(file_path)
            else:
                extracted_text = self.extract_text_from_txt(file_path)
            ast_json = {"extracted_text": extracted_text}
        else:
            try:
                with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                    code_content = f.read()
                parsed_data = self.parsing_service.parse_and_normalize(code_content, filename)
                ast_json = parsed_data["normalized"]
                status = "COMPLETED"
            except Exception:
                ast_json = None
                status = "COMPLETED"

        existing = await self.repo.get_by_filename(user.id, filename)
        if existing:
            if existing.file_path != file_path and os.path.exists(existing.file_path):
                try:
                    os.remove(existing.file_path)
                except Exception:
                    pass
            existing.file_path = file_path
            existing.language = language or "unknown"
            existing.ast_json = ast_json
            existing.status = status
            sub = await self.repo.update(existing)
            await self.sync_hise_comparisons()
            return sub

        submission = Submission(
            id=sub_id,
            user_id=user.id,
            filename=filename,
            file_path=file_path,
            language=language or "unknown",
            ast_json=ast_json,
            status=status
        )

        sub = await self.repo.create(submission)
        await self.sync_hise_comparisons()
        return sub

    async def process_uploaded_archive(self, zip_path: str, user: User) -> List[Submission]:
        """Decompresses ZIP archives, preserves relative folder paths, and processes internal files."""
        submissions = []
        user_upload_dir = os.path.join(settings.UPLOAD_DIR, user.id)
        os.makedirs(user_upload_dir, exist_ok=True)

        with tempfile.TemporaryDirectory() as tmpdir:
            try:
                with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                    for member in zip_ref.infolist():
                        filename = os.path.basename(member.filename)
                        if not filename or member.filename.startswith("/") or ".." in member.filename:
                            continue
                        zip_ref.extract(member, tmpdir)
            except Exception as e:
                raise BadRequestError(detail=f"Corrupt or invalid ZIP archive: {str(e)}")

            for root, _, files in os.walk(tmpdir):
                for file in files:
                    file_path = os.path.join(root, file)
                    if "__MACOSX" in file_path or file.startswith("."):
                        continue

                    rel_path = os.path.relpath(file_path, tmpdir).replace("\\", "/")
                    sub_id = uuid.uuid4().hex
                    safe_file_name = os.path.basename(file)
                    dest_file_path = os.path.join(user_upload_dir, f"{sub_id}_{safe_file_name}")
                    shutil.copy2(file_path, dest_file_path)

                    sub = await self.process_single_file(sub_id, rel_path, dest_file_path, user)
                    if sub:
                        submissions.append(sub)

        await self.sync_hise_comparisons()
        return submissions
