from typing import Any, Dict
from doc_agent_workflow.agents.base import BaseAgent
from doc_agent_workflow.models import AgentMessage


class ReportAgent(BaseAgent):
    name = "ReportAgent"

    def run(self, context: Dict[str, Any]) -> AgentMessage:
        final_text = context.get("rewritten_text") or context.get("raw_text", "")
        checks = context.get("checks", {})
        report = ["# Agent 工作流处理结果", "", "## 输出内容", "", final_text, "", "## 校验信息"]
        for k, v in checks.items():
            report.append(f"- {k}: {v}")
        context["final_output"] = "\n".join(report)
        return AgentMessage(agent=self.name, content="报告生成完成。", metadata={"format": "markdown"})
