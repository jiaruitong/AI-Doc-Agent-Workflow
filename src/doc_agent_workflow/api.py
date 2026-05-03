from fastapi import FastAPI
from pydantic import BaseModel
from doc_agent_workflow.models import TaskSpec, WorkflowResult
from doc_agent_workflow.pipeline import run_workflow

app = FastAPI(title="AI Doc Agent Workflow", version="0.1.0")


class RunRequest(BaseModel):
    text: str
    task: TaskSpec


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/tasks/run", response_model=WorkflowResult)
def run_task(req: RunRequest) -> WorkflowResult:
    return run_workflow(req.text, req.task)
