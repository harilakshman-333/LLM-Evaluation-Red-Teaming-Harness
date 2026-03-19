"""
main.py
FastAPI app for LLM evaluation harness.
"""

from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, RedirectResponse
from harness.core.runner import Runner

app = FastAPI()
runner = Runner()

@app.post("/run")
def run_eval():
    results = runner.run()
    # Save results to DB and CSV
    return {"status": "completed", "results": [r.dict() for r in results]}

@app.get("/results")
def get_results():
    # Placeholder: Load results from DB
    return {"results": []}

@app.get("/report")
def get_report():
    return FileResponse("../reporting/report.html")

@app.get("/dashboard")
def get_dashboard():
    return RedirectResponse(url="http://localhost:8501")
