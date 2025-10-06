from fastapi import FastAPI
from .routers import resume, jd

app = FastAPI()

app.include_router(resume.router, prefix="/api/v1")
app.include_router(jd.router, prefix="/api/v1")

@app.get("/api/v1/health")
def read_health():
    return {"ok": True}