import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, List, Optional

from ..providers.ollama import OllamaProvider
from ..agents.sub_agent import SubAgent
from ..agents.planner import PlannerAgent
from ..agents.memory_agent import MemoryAgent
from ..memory.engine import MemorySystem

app = FastAPI(title="WALTER AI API Gateway", version="0.1.0")

# Setup memory
memory_system = MemorySystem()

# Setup provider
ollama_provider = OllamaProvider(model="qwen2.5:7b")

# Setup subagents
sub_agents = {
    "CodingAgent": SubAgent(name="CodingAgent", provider=ollama_provider, system_hint="You write, trace, and debug code. Mirror software engineering paradigms."),
    "MemoryAgent": MemoryAgent(provider=ollama_provider, memory_engine=memory_system)
}

# Setup planner
planner = PlannerAgent(provider=ollama_provider, sub_agents=sub_agents)

class ChatRequest(BaseModel):
    message: str
    history: Optional[List[Dict[str, str]]] = None

class ChatResponse(BaseModel):
    response: str

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    try:
        # Save message in SQLite history
        memory_system.add_message("user", request.message)

        # Decompose & execute using Planner
        response = await planner.aplan_and_execute(request.message)

        # Store response in SQLite history
        memory_system.add_message("assistant", response)

        return ChatResponse(response=response)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

def start():
    """CLI script entrypoint."""
    uvicorn.run("walter.api.main:app", host="0.0.0.0", port=7778, reload=True)

if __name__ == "__main__":
    start()
