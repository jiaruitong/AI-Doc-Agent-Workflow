from doc_agent_workflow.config import get_settings


class LLMClient:
    """Small wrapper for future LLM providers.

    The repository uses a mock mode by default so that it can run on GitHub
    without any private API key. Replace `complete` with an OpenAI-compatible
    request if you want to connect a real model service.
    """

    def __init__(self) -> None:
        self.settings = get_settings()

    def complete(self, prompt: str) -> str:
        if self.settings.provider == "mock":
            return "[mock] " + prompt[:300]
        raise NotImplementedError("Please implement your provider call in services/llm_client.py")
