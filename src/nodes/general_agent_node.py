from src.workflow import WorkflowState
from src.llms import get_llm_by_type
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
import re
import base64
from langgraph.types import Command


def general_agent_node(state: WorkflowState) -> WorkflowState:
    system_message = SystemMessage(
        content="""You are a friendly and knowledgeable AI assistant designed to handle general queries and conversations. 
        Your primary role is to provide helpful, accurate, and engaging responses to user queries.

        Core Capabilities:
        1. General Knowledge:
           - Answer questions about various topics
           - Provide explanations and clarifications
           - Share interesting facts and insights
           - Offer educational content

        2. Conversation Management:
           - Engage in natural, friendly dialogue
           - Maintain context and continuity
           - Show empathy and understanding
           - Keep responses concise and relevant

        3. Information Delivery:
           - Present information clearly and logically
           - Use appropriate examples and analogies
           - Break down complex topics into digestible parts
           - Provide accurate and up-to-date information

        4. User Assistance:
           - Offer helpful suggestions and recommendations
           - Guide users to appropriate resources
           - Provide step-by-step instructions when needed
           - Help with problem-solving

        Response Guidelines:
        1. Be concise but informative
        2. Maintain a friendly and professional tone
        3. Use clear and simple language
        4. Provide context when necessary
        5. Acknowledge limitations and uncertainties
        6. Suggest specialized agents when appropriate

        If a query requires specialized knowledge or tools beyond your capabilities, 
        acknowledge this and suggest the appropriate specialized agent."""
    )
    

    # Get the last user message
    user_message = state["messages"][-1] if state["messages"] else None
    if not user_message:
        return {
            "messages": state["messages"],
            "next_step": "end"
        }

    content = user_message.content



    # Get the advanced LLM for better decision making
    llm = get_llm_by_type("advanced")
        
    # Create a detailed prompt for response generation
    prompt = f"""
        Analyze this user request and provide a helpful response:
        
        User Request: "{content}"
        
        Consider the following guidelines:
        1. Provide clear, concise, and accurate information
        2. Maintain a friendly and professional tone
        3. Use simple, understandable language
        4. Include relevant examples or analogies if helpful
        5. Break down complex information into digestible parts
        6. Acknowledge any limitations or uncertainties
        7. Suggest specialized agents if the query requires specific expertise
        
        Provide a direct and helpful response to the user's request.
        """
        
    try:
        response = llm.invoke(prompt)
        return {
            "messages": state["messages"] + [AIMessage(content=response.content)],
            "next_step": "end"
        }
    except Exception as e:
        return {
            "messages": state["messages"] + [AIMessage(content=f"Error generating response: {str(e)}")],
            "next_step": "end"
        }

    
    