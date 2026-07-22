from typing import Dict, List, Any
import asyncio
from .base import BaseAgent
from .sub_agent import SubAgent
from ..providers.base import BaseProvider

class PlannerAgent(BaseAgent):
    """
    The main orchestrator of Walter AI.
    It takes user input, breaks it down into subtasks, delegates to SubAgents, and aggregates results.
    """
    def __init__(self, provider: BaseProvider, sub_agents: Dict[str, SubAgent]):
        super().__init__("Planner", provider, system_hint="You are Walter, an intelligent AI Operating System orchestrator. You plan workflows and delegate to specialized sub-agents.")
        self.sub_agents = sub_agents

    async def aplan_and_execute(self, user_request: str) -> str:
        """
        Async orchestration loop.
        """
        # Step 1: Decomposition (Mocked Logic)
        print(f"[Walter Planner] Planning: {user_request}")

        tasks = []
        if "code" in user_request.lower() and "CodingAgent" in self.sub_agents:
            tasks.append(asyncio.to_thread(self.sub_agents["CodingAgent"].run_subtask, user_request))
        else:
            tasks.append(asyncio.to_thread(self.execute, user_request))

        results = await asyncio.gather(*tasks)
        return "\n".join(results)
