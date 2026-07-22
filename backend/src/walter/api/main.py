import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, List, Optional

from ..providers.custom_openai import CustomOpenAIProvider
from ..agents.sub_agent import SubAgent
from ..agents.planner import PlannerAgent
from ..agents.memory_agent import MemoryAgent
from ..memory.engine import MemorySystem
from ..core.config import WalterConfig

app = FastAPI(title="WALTER AI API Gateway", version="0.1.0")

# Allow CORS for local dev
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
    expose_headers=["*"],
)

config = WalterConfig()

# Setup memory
try:
    memory_system = MemorySystem()
except Exception as e:
    print(f"Error starting memory system: {e}")
    memory_system = None

# Setup provider (Use config for automatic correct model!)
ollama_provider = CustomOpenAIProvider(model="qwen3:8b")

# Setup subagents
sub_agents = {
    "CodingAgent": SubAgent(name="CodingAgent", provider=ollama_provider, system_hint="You write, trace, and debug code. Mirror software engineering paradigms."),
    "MemoryAgent": MemoryAgent(provider=ollama_provider, memory_engine=memory_system) if memory_system else None
}
# Filter out None if memory failed
sub_agents = {k: v for k, v in sub_agents.items() if v is not None}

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
        if memory_system:
            # Save message in SQLite history
            memory_system.add_message("user", request.message)

        # Decompose & execute using Planner
        response = await planner.aplan_and_execute(request.message)

        if memory_system:
            # Store response in SQLite history
            memory_system.add_message("assistant", response)

        return ChatResponse(response=response)
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

def start():
    """CLI script entrypoint."""
    uvicorn.run("walter.api.main:app", host="0.0.0.0", port=7778, reload=True)

if __name__ == "__main__":
    start()
