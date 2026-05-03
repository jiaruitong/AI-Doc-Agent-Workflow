from typing import Any, Dict
from doc_agent_workflow.agents.base import BaseAgent
from doc_agent_workflow.models import AgentMessage


class ValidationAgent(BaseAgent):
    name = "ValidationAgent"

    def run(self, context: Dict[str, Any]) -> AgentMessage:
        text = context.get("rewritten_text") or context.get("raw_text", "")
        checks = {
            "not_empty": bool(text.strip()),
            "length": len(text),
            "has_agent_term": "Agent" in text or "agent" in text.lower(),
            "has_token_term": "Token" in text or "token" in text.lower(),
        }
        context["checks"] = checks
        ok = all(checks.values())
        return AgentMessage(
            agent=self.name,
            content="校验通过。" if ok else "校验完成，但存在需要人工复核的项目。",
            metadata=checks,
        )
