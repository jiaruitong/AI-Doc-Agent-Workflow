from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field


class TaskSpec(BaseModel):
    task_type: str = Field(default="rewrite_and_validate")
    goal: str
    output_format: str = Field(default="markdown")
    constraints: List[str] = Field(default_factory=list)


class AgentMessage(BaseModel):
    agent: str
    content: str
    metadata: Dict[str, Any] = Field(default_factory=dict)


class WorkflowResult(BaseModel):
    task_type: str
    summary: str
    messages: List[AgentMessage]
    final_output: str
    checks: Dict[str, Any] = Field(default_factory=dict)
    token_estimate: Optional[int] = None
