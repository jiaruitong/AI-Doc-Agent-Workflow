from typing import Any, Dict
from doc_agent_workflow.agents.base import BaseAgent
from doc_agent_workflow.models import AgentMessage


class RewriteAgent(BaseAgent):
    name = "RewriteAgent"

    def run(self, context: Dict[str, Any]) -> AgentMessage:
        paragraphs = context.get("paragraphs", [])
        constraints = context["task"].constraints
        rewritten = []
        for p in paragraphs:
            if len(p) < 30:
                new_p = p
            else:
                # 本地演示版：不调用外部模型，只做轻量化的句式调整。
                new_p = (
                    p.replace("首先", "一方面")
                    .replace("其次", "另一方面")
                    .replace("最后", "后续来看")
                    .replace("因此", "所以")
                    .replace("较为", "比较")
                )
            rewritten.append(new_p)
        context["rewritten_text"] = "\n\n".join(rewritten)
        return AgentMessage(
            agent=self.name,
            content="内容改写完成。演示版已按普通本科生表达习惯进行轻量调整。",
            metadata={"constraints": constraints},
        )
