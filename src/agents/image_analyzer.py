from langchain_core.messages import BaseMessage

from src.llms.llm import get_llm_by_type
from src.config.agents import AGENT_LLM_MAP

class ImageGeneratorAgent:
    def __init__(self):
        self.llm = get_llm_by_type(AGENT_LLM_MAP["image_generator"])

    def invoke(self, messages: List[BaseMessage]) -> BaseMessage:
        return self.llm.invoke(messages)

image_generator_agent = ImageGeneratorAgent()
