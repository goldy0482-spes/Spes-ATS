import pytest
from fastapi.testclient import TestClient
from backend.app.main import app
import io

client = TestClient(app)

def test_health_check():
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json() == {"ok": True}

def test_upload_resume():
    # Use an in-memory file for the upload
    resume_content = b"dummy resume content"
    response = client.post(
        "/api/v1/candidate/resume",
        files={"file": ("dummy_resume.pdf", io.BytesIO(resume_content), "application/pdf")}
    )

    assert response.status_code == 200
    assert response.json() == {
        "filename": "dummy_resume.pdf",
        "parsed": {
            "skills": ["Python"],
            "exp_years": 3
        }
    }

def test_structure_jd():
    response = client.post(
        "/api/v1/internal/ai/structure-jd",
        json={"text": "We are looking for a great software engineer."}
    )
    assert response.status_code == 200
    assert response.json() == {
        "title": "Software Engineer",
        "skills": ["Python", "FastAPI"],
        "location": "Remote"
    }