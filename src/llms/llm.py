from src.config.llms import LLM_CONFIG
from src.config.env import GOOGLE_API_KEY
from langchain_google_genai import ChatGoogleGenerativeAI

def get_llm_by_type(llm_type: str) -> LLM:
    if llm_type == "basic":
        llm_basic = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash",
            google_api_key=GOOGLE_API_KEY,
            temperature=0.5,
            max_tokens=1024,
            top_p=0.95,
        )
        return llm_basic
    elif llm_type == "advanced":
        llm_advanced = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash-preview-04-17",
            google_api_key=GOOGLE_API_KEY,
            temperature=0.5,
            max_tokens=1024,
            top_p=0.95,
        )
        return llm_advanced
    elif llm_type == "vision":
        llm_vision = ChatGoogleGenerativeAI(
            model="gemini-pro-vision",
            google_api_key=GOOGLE_API_KEY,
            temperature=0.5,
            max_tokens=1024,
            top_p=0.95,
        )
        return llm_vision
    else:
        raise ValueError(f"Invalid LLM type: {llm_type}")


