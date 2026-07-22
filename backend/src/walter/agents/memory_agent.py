"""
Memory Agent — Bridges User Intent and Memory System
"""
from typing import List
from ..agents.sub_agent import SubAgent
from ..providers.base import BaseProvider
from ..memory.engine import MemorySystem

class MemoryAgent(SubAgent):
    def __init__(self, provider: BaseProvider, memory_engine: MemorySystem):
        super().__init__("MemoryAgent", provider, system_hint="You manage long-term memory for Walter AI.")
        self.memory = memory_engine

    def learn(self, fact: str):
        print(f"[Memory Agent] Learning fact: {fact}")
        self.memory.store_fact(fact)

    def recall(self, query: str) -> str:
        facts = self.memory.retrieve_facts(query)
        if not facts:
            return "No relevant information in memory."
        return f"Recall results: {'; '.join(facts)}"

    async def run_subtask(self, subtask_description: str, shared_memory: str = "") -> str:
        # Loop implementation
        if "learn" in subtask_description.lower():
            fact = subtask_description.split(":", 1)[-1].strip()
            self.memory.store_fact(fact)
            return f"Memorized: {fact}"
        elif "recall" in subtask_description.lower():
            query = subtask_description.split(":", 1)[-1].strip()
            facts = self.memory.retrieve_facts(query)
            return f"Found: {facts}"
        return "Unknown memory action."
