from typing import List, Dict, Any, Callable
from ..providers.base import BaseProvider

class BaseAgent:
    """Base class for all Walter agents (Planner, Vision, File, etc.)"""

    def __init__(self, name: str, provider: BaseProvider, tools: Dict[str, Callable] = None, system_hint: str = ""):
        self.name = name
        self.provider = provider
        self.tools = tools or {}
        self.system_hint = system_hint

    def execute(self, task: str, context: str = "") -> str:
        """Executes a task. Should be overridden by specific agents if they need custom loops."""
        system_prompt = f"You are {self.name}. {self.system_hint}"
        if context:
            system_prompt += f"\n\nContext:\n{context}"

        # Simple single turn execution (can be expanded for tool use loops)
        from ..providers.base import Message
        return self.provider.chat([Message(role="user", content=task)], system=system_prompt, stream=False)
