import io
import zipfile

def test_upload_single_source_file(client):
    """Verifies that an instructor can upload a single source code file and get a pending submission listing."""
    # 1. Login with seeded faculty account
    login = client.post(
        "/api/v1/auth/login", 
        data={"username": "faculty@vit.ac.in", "password": "faculty123"}
    )
    assert login.status_code == 200
    token = login.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # 2. Upload Python source file payload
    code_content = b"def sum(a, b):\n    return a + b\n"
    file_payload = {"file": ("calculation.py", code_content, "text/plain")}
    
    response = client.post("/api/v1/submissions/upload", files=file_payload, headers=headers)
    assert response.status_code == 201
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 1
    assert data[0]["filename"] == "calculation.py"
    assert data[0]["language"] == "python"
    assert data[0]["status"] in ["COMPLETED", "PENDING"]


def test_upload_archive_zip(client):
    """Verifies that uploading a ZIP archive decompresses contents and registers all supported files."""
    # 1. Login
    login = client.post(
        "/api/v1/auth/login", 
        data={"username": "faculty@vit.ac.in", "password": "faculty123"}
    )
    assert login.status_code == 200
    token = login.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # 2. Generate ZIP file in-memory containing C++ source code and plain text files
    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, "a", zipfile.ZIP_DEFLATED) as zip_file:
        zip_file.writestr("project/code.cpp", "int main() { return 0; }")
        zip_file.writestr("project/description.txt", "Topic: Ast tree comparison.")
        
    zip_buffer.seek(0)
    file_payload = {"file": ("student_submission.zip", zip_buffer, "application/zip")}

    # 3. Post request
    response = client.post("/api/v1/submissions/upload", files=file_payload, headers=headers)
    assert response.status_code == 201
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 2  # code.cpp (source) and description.txt (document)
    
    filenames = [s["filename"] for s in data]
    assert any("code.cpp" in f for f in filenames)
    assert any("description.txt" in f for f in filenames)
