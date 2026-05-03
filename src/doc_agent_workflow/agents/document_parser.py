from typing import Any, Dict
from doc_agent_workflow.agents.base import BaseAgent
from doc_agent_workflow.models import AgentMessage


class DocumentParserAgent(BaseAgent):
    name = "DocumentParserAgent"

    def run(self, context: Dict[str, Any]) -> AgentMessage:
        text = context.get("raw_text", "").strip()
        paragraphs = [p.strip() for p in text.splitlines() if p.strip()]
        context["paragraphs"] = paragraphs
        return AgentMessage(
            agent=self.name,
            content=f"文档解析完成，共识别 {len(paragraphs)} 个有效段落。",
            metadata={"paragraph_count": len(paragraphs)},
        )
