from fastapi import FastAPI
from schemas import Incident
from orchestrator import run_workflow

app = FastAPI()

@app.post("/analyze")
async def analyze(incident: Incident):
    return await run_workflow(incident)