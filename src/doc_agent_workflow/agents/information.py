from typing import Any, Dict
from doc_agent_workflow.agents.base import BaseAgent
from doc_agent_workflow.models import AgentMessage


KEYWORDS = ["Agent", "Prompt", "Token", "Word", "Excel", "OCR", "文档", "表格", "校验"]


class InformationAgent(BaseAgent):
    name = "InformationAgent"

    def run(self, context: Dict[str, Any]) -> AgentMessage:
        text = context.get("raw_text", "")
        hits = [kw for kw in KEYWORDS if kw.lower() in text.lower()]
        context["keywords"] = hits
        return AgentMessage(
            agent=self.name,
            content="已提取关键信息：" + ("、".join(hits) if hits else "未发现预设关键词"),
            metadata={"keywords": hits},
        )
