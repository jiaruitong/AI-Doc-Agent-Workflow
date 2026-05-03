from abc import ABC, abstractmethod
from typing import Any, Dict
from doc_agent_workflow.models import AgentMessage


class BaseAgent(ABC):
    name: str = "BaseAgent"

    @abstractmethod
    def run(self, context: Dict[str, Any]) -> AgentMessage:
        raise NotImplementedError
