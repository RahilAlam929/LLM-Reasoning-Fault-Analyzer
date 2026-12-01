from __future__ import annotations
from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from .schemas import AnalyzeRequest, AnalyzeResponse
from .analyzer import analyze

app = FastAPI(title="AI Fault Localization System", version="1.0.0",
    description="Research MVP for reasoning-fault classification and code-level diagnostic evidence.")
STATIC = Path(__file__).parent / "static"
app.mount("/static", StaticFiles(directory=STATIC), name="static")

@app.get("/", include_in_schema=False)
def home():
    return FileResponse(STATIC / "index.html")

@app.get("/health")
def health():
    return {"status": "ok", "service": "ai-fault-localization"}

@app.get("/sample")
def sample():
    return {
        "code": "n = int(input())\nprint(n + 1)\n",
        "hypotheses": ["Planning task: compute the required result", "Plan Step: read n", "Executing step: print result"],
        "tests": [{"input": "4\n", "expected_output": "5"}]
    }

@app.post("/analyze", response_model=AnalyzeResponse)
def analyze_endpoint(request: AnalyzeRequest):
    return analyze(request)
