from typing import Literal

# Define available LLM types
LLMType = Literal["basic", "advanced", "vision"]

# Define agent-LLM mapping
AGENT_LLM_MAP: dict[str, LLMType] = {
    "image_analyzer": "vision",  
    "orchestrator": "advanced", 
    "researcher": "basic", 
    "coder": "advanced",  
    "browser": "basic",  
    "reporter": "basic",
}