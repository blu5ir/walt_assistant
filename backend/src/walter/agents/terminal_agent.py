from .sub_agent import SubAgent

class TerminalAgent(SubAgent):
    def __init__(self, provider, tools: dict = None):
        super().__init__("TerminalAgent", provider, tools or {}, system_hint="You are a safe terminal commander. Execute shell commands.")
        self.tool_executor = type('Executor', (), {'execute_single': lambda self, *args: "Shell execution..."})()

    async def run_subtask(self, subtask_description: str, context: str = "") -> str:
        # TODO: Implement a loop that iterates over tool calls if LLM requests multiple
        # For now, just execute via the executor
        return await self.tool_executor.execute_single("run_command", {"command": subtask_description})
