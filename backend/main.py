from fastapi import FastAPI, BackgroundTasks
from pydantic import BaseModel
from typing import Dict, Any
from agents.workflow import run_analysis_workflow
import uuid

app = FastAPI(title="Financial Analysis API")

class AnalysisRequest(BaseModel):
    ticker: str

# In-memory store for task status (for simplicity in this example)
tasks: Dict[str, Any] = {}

@app.post("/api/analyze")
async def start_analysis(request: AnalysisRequest, background_tasks: BackgroundTasks):
    task_id = str(uuid.uuid4())
    tasks[task_id] = {"status": "processing", "result": None}
    background_tasks.add_task(process_analysis, task_id, request.ticker)
    return {"task_id": task_id, "status": "processing"}

@app.get("/api/status/{task_id}")
async def get_status(task_id: str):
    if task_id not in tasks:
        return {"error": "Task not found"}
    return tasks[task_id]

def process_analysis(task_id: str, ticker: str):
    try:
        # Run the LangGraph multi-agent workflow
        result = run_analysis_workflow(ticker)
        tasks[task_id] = {"status": "completed", "result": result}
    except Exception as e:
        tasks[task_id] = {"status": "failed", "error": str(e)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
