import os
import zipfile
import shutil
import tempfile
from fastapi import APIRouter, UploadFile, File, BackgroundTasks, HTTPException
from app.workers.celery_app import process_submission_pipeline

router = APIRouter(prefix="/batch", tags=["Batch Processing"])

# Multi-language file extension mapping
EXTENSION_MAP = {
    ".py": "python",
    ".js": "javascript",
    ".java": "java",
    ".cpp": "cpp",
    ".cc": "cpp",
    ".c": "c",
    ".h": "cpp",
    ".go": "go",
    ".rs": "rust"
}

@router.post("/upload-classroom-zip")
async def upload_classroom_zip(
    assignment_id: str, 
    file: UploadFile = File(...)
):
    """
    Ingests a single bulk classroom submission ZIP archive, unzips it in an isolated workspace,
    extracts student IDs from filenames, and queues batch processing.
    """
    if not file.filename.endswith('.zip'):
        raise HTTPException(status_code=400, detail="Invalid payload. File must be a standard compressed zip package (.zip).")

    temp_dir = tempfile.mkdtemp(prefix=f"veritas_batch_{assignment_id}_")
    temp_zip_path = os.path.join(temp_dir, f"uploaded_{assignment_id}.zip")
    extract_dir = os.path.join(temp_dir, f"extracted_{assignment_id}")
    os.makedirs(extract_dir, exist_ok=True)

    try:
        # Save uploaded stream to temporary disk
        with open(temp_zip_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Safely extract archive
        with zipfile.ZipFile(temp_zip_path, 'r') as zip_ref:
            zip_ref.extractall(extract_dir)

        task_dispatched_count = 0
        parsed_submissions = []

        # Walk through extracted files
        for root_dir, _, files in os.walk(extract_dir):
            for filename in files:
                file_path = os.path.join(root_dir, filename)
                _, file_ext = os.path.splitext(filename)

                if file_ext.lower() in EXTENSION_MAP:
                    detected_lang = EXTENSION_MAP[file_ext.lower()]
                    
                    # Derive student identifier from filename convention
                    clean_name = os.path.splitext(filename)[0]
                    student_id = clean_name.split('_')[0] if '_' in clean_name else clean_name

                    try:
                        with open(file_path, 'r', encoding='utf-8', errors='ignore') as code_file:
                            raw_code = code_file.read()
                        
                        if len(raw_code.strip()) > 10:
                            # Process locally or dispatch to worker queue
                            res = process_submission_pipeline(student_id, detected_lang, raw_code)
                            parsed_submissions.append(student_id)
                            task_dispatched_count += 1
                    except Exception as e:
                        print(f"Skipping file {filename}: {str(e)}")

        return {
            "status": "PROCESSING",
            "assignment_id": assignment_id,
            "total_files_discovered": task_dispatched_count,
            "students_queued": parsed_submissions,
            "message": f"Successfully parsed classroom ZIP. {task_dispatched_count} submissions processed and indexed."
        }

    finally:
        # Clean up temporary disk files safely
        if os.path.exists(temp_dir):
            shutil.rmtree(temp_dir, ignore_errors=True)
