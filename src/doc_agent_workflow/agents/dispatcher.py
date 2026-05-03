from typing import Any, Dict
from doc_agent_workflow.agents.base import BaseAgent
from doc_agent_workflow.models import AgentMessage


class DispatcherAgent(BaseAgent):
    name = "DispatcherAgent"

    def run(self, context: Dict[str, Any]) -> AgentMessage:
        task = context["task"]
        text = context.get("raw_text", "")
        if "表格" in task.goal or "Excel" in task.goal:
            route = ["parse", "extract", "validate", "report"]
        elif "改写" in task.goal or "润色" in task.goal:
            route = ["parse", "rewrite", "validate", "report"]
        else:
            route = ["parse", "extract", "rewrite", "validate", "report"]
        context["route"] = route
        return AgentMessage(
            agent=self.name,
            content=f"已识别任务类型：{task.task_type}；输入长度约 {len(text)} 字符；执行链路为：{' -> '.join(route)}。",
            metadata={"route": route},
        )
