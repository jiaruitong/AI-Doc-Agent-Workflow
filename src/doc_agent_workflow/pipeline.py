from doc_agent_workflow.agents import (
    DispatcherAgent,
    DocumentParserAgent,
    InformationAgent,
    RewriteAgent,
    ValidationAgent,
    ReportAgent,
)
from doc_agent_workflow.models import TaskSpec, WorkflowResult
from doc_agent_workflow.utils.metrics import estimate_tokens


def run_workflow(raw_text: str, task: TaskSpec) -> WorkflowResult:
    context = {"raw_text": raw_text, "task": task}
    agents = [
        DispatcherAgent(),
        DocumentParserAgent(),
        InformationAgent(),
        RewriteAgent(),
        ValidationAgent(),
        ReportAgent(),
    ]
    messages = [agent.run(context) for agent in agents]
    final_output = context.get("final_output", raw_text)
    return WorkflowResult(
        task_type=task.task_type,
        summary="; ".join(m.content for m in messages[:2]),
        messages=messages,
        final_output=final_output,
        checks=context.get("checks", {}),
        token_estimate=estimate_tokens(raw_text + final_output),
    )
