from typing import Dict
from .base import BaseAgent
from ..providers.base import BaseProvider

class SubAgent(BaseAgent):
    """
    A specialized agent that handles specific domain tasks.
    E.g. CodingAgent, BrowserAgent, TerminalAgent.
    """
    def __init__(self, name: str, provider: BaseProvider, tools: dict = None, system_hint: str = ""):
        super().__init__(name, provider, tools, system_hint)

    def run_subtask(self, subtask_description: str, shared_memory: str = "") -> str:
        """Executes a defined subtask within context constraints."""
        return self.execute(task=subtask_description, context=shared_memory)
