from fastapi import APIRouter, UploadFile, File
from pydantic import BaseModel

router = APIRouter()

class ResumeResponse(BaseModel):
    filename: str
    parsed: dict

@router.post("/candidate/resume", response_model=ResumeResponse)
async def upload_resume(file: UploadFile = File(...)):
    return {
        "filename": file.filename,
        "parsed": {
            "skills": ["Python"],
            "exp_years": 3
        }
    }