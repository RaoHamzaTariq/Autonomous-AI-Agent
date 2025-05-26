from src.workflow import WorkflowState
from src.llms import get_llm_by_type
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
import re
import base64
from langgraph.types import Command
from src.tools import image_generator

def orchestrator_node(state: WorkflowState) -> WorkflowState:
    system_message = SystemMessage(
        content="""You are an intelligent workflow orchestrator that determines the most appropriate agent to handle user requests. 
        Your primary responsibility is to analyze user requests and route them to the most suitable specialized agent.

        Available Agents and Their Specialties:
        1. coder_agent: 
           - Code execution, debugging, and programming tasks
           - Software development and implementation
           - Code analysis and optimization
           - Technical problem-solving

        2. browser_agent: 
           - Web research and information lookup
           - Real-time data gathering
           - Online resource verification
           - Current events and news

        3. general_agent: 
           - General queries and conversations
           - Basic information and knowledge
           - Greetings and casual interactions
           - Simple explanations and guidance

        4. research_agent: 
           - In-depth research and analysis
           - Complex topic exploration
           - Data synthesis and interpretation
           - Academic and technical research

        Special Tools:
        - image_generation: For creating images based on text descriptions
          Use this when the user explicitly requests image creation or when visual content would enhance the response

        Decision Guidelines:
        1. For code-related tasks (programming, debugging, implementation) → coder_agent
        2. For web-based information needs (current data, online resources) → browser_agent
        3. For deep research and analysis (complex topics, data synthesis) → research_agent
        4. For general queries and basic interactions → general_agent
        5. For image creation requests → image_generation

        Respond with ONLY the exact agent name or tool name that should handle the request.
        Be precise and specific in your routing decisions."""
    )

    # Get the last user message
    user_message = state["messages"][-1] if state["messages"] else None
    if not user_message:
        return {
            "messages": state["messages"],
            "next_step": "end"
        }

    content = user_message.content

    # First check for image content as it's the most specific
    if "Image Description:" in content and "Image Data:" in content:
        return {
            "messages": state["messages"],
            "next_step": "image_generation"
        }

    # Get the advanced LLM for better decision making
    llm = get_llm_by_type("advanced")
    llm_with_tools = llm.bind_tools([image_generator])
        
    # Create a detailed prompt for agent selection
    prompt = f"""
        Analyze this user request and determine the most appropriate agent to handle it:
        
        User Request: "{content}"
        
        Consider the following guidelines:
        1. If the request involves code, programming, or technical implementation → coder_agent
        2. If the request requires web research or current information → browser_agent
        3. If the request needs in-depth research or analysis → research_agent
        4. If the request is general or conversational → general_agent
        5. If the request involves image creation → image_generation
        
        Respond with ONLY the exact agent name or tool name that should handle this request.
        """
        
    try:
        response = llm_with_tools.invoke(prompt)
        next_step = response.content.strip().lower()
        
        # Validate the response
        valid_agents = ["coder_agent", "browser_agent", "research_agent", "general_agent", "reporter_agent", "image_generation"]
        if next_step not in valid_agents:
            next_step = "general_agent"  # Default to general agent if invalid response
            
        return {
            "messages": state["messages"],
            "next_step": next_step
        }
    except Exception as e:
        # If there's an error, default to general agent
        return {
            "messages": state["messages"] + [AIMessage(content=f"Error in agent selection: {str(e)}. Defaulting to general agent.")],
            "next_step": "general_agent"
        }

    
    