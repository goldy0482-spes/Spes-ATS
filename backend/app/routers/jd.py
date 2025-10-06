from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class JdRequest(BaseModel):
    text: str

class JdResponse(BaseModel):
    title: str
    skills: list[str]
    location: str

@router.post("/internal/ai/structure-jd", response_model=JdResponse)
async def structure_jd(request: JdRequest):
    return {
        "title": "Software Engineer",
        "skills": ["Python", "FastAPI"],
        "location": "Remote"
    }