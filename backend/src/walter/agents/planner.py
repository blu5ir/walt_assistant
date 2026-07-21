from typing import Dict, List
import json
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

    def plan_and_execute(self, user_request: str) -> str:
        """
        1. Analyzes request and decides if delegation is needed.
        2. Creates an execution plan.
        3. Delegates to specialized sub-agents sequentially or parallelly (mocked as sequential for now).
        4. Synthesizes final response.
        """
        # Step 1: Decomposition (Simplified)
        print(f"[Walter Planner] Analyzing request: {user_request}")

        # Here we mock delegation to sub-agents. Later we parse JSON plan.
        # For example, if request mentions "code" we delegate to CodingAgent

        results = []
        if "code" in user_request.lower() and "CodingAgent" in self.sub_agents:
            print("[Walter Planner] Delegating to CodingAgent")
            res = self.sub_agents["CodingAgent"].run_subtask(user_request)
            results.append(f"Coding Result: {res}")
        else:
            # Fallback to direct resolution
            res = self.execute(user_request)
            results.append(res)

        final_answer = "\n".join(results)
        return final_answer
