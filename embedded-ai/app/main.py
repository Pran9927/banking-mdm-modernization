from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from app.orchestrator import route_request

ROOT = Path(__file__).resolve().parent
app = FastAPI(title="Embedded AI Engineering Workbench", version="0.1.0")
app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")

class ChatRequest(BaseModel):
    message: str = Field(min_length=3, max_length=12000)
    domain: str = "auto"

@app.get("/", response_class=HTMLResponse)
def home():
    return (ROOT / "static" / "index.html").read_text(encoding="utf-8")

@app.get("/health")
def health():
    return {"status": "ok", "mode": "starter-template"}

@app.post("/api/chat")
def chat(request: ChatRequest):
    return route_request(request.message, request.domain)
