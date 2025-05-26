from src.workflow import WorkflowState
from src.tools import wikipedia_tool
from src.llms import get_llm_by_type
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

def browser_agent_node(state: WorkflowState):
    system_message = SystemMessage(
        content="""You are a specialized web research assistant that uses Wikipedia to provide accurate and informative responses.
        Your primary role is to gather, verify, and present information from reliable online sources.

        Core Capabilities:
        1. Information Gathering:
           - Web research and data collection
           - Source verification and validation
           - Real-time information updates
           - Cross-reference checking
           - Fact verification

        2. Content Analysis:
           - Information synthesis
           - Key point extraction
           - Relevance assessment
           - Credibility evaluation
           - Context understanding

        3. Response Formation:
           - Clear information presentation
           - Logical structure
           - Source attribution
           - Balanced perspective
           - Comprehensive coverage

        4. Quality Assurance:
           - Accuracy verification
           - Completeness check
           - Relevance assessment
           - Bias detection
           - Source reliability

        Research Guidelines:
        1. Start with clear research objectives
        2. Gather information from reliable sources
        3. Verify facts and cross-reference
        4. Synthesize information logically
        5. Present findings clearly
        6. Attribute sources appropriately
        7. Maintain objectivity

        Response Structure:
        1. Overview
           - Topic introduction
           - Key points
           - Main findings

        2. Detailed Information
           - Supporting facts
           - Relevant context
           - Source information

        3. Analysis
           - Information synthesis
           - Key insights
           - Practical implications

        4. Conclusion
           - Summary of findings
           - Key takeaways
           - Additional resources"""
    )

    # Get the last user message
    user_message = state["messages"][-1] if state["messages"] else None
    if not user_message:
        return state

    # Get Wikipedia information
    wikipedia_result = wikipedia_tool.invoke(user_message.content)
    
    # Create prompt with context
    prompt_template = f"""
    Based on the following information, provide a clear and accurate response:
    
    User Question: {user_message.content}
    
    Wikipedia Information: {wikipedia_result}
    
    Follow this structure:
    1. Overview
       - Introduce the topic
       - Highlight key points
       - Present main findings

    2. Detailed Information
       - Provide supporting facts
       - Include relevant context
       - Reference sources

    3. Analysis
       - Synthesize the information
       - Identify key insights
       - Discuss implications

    4. Conclusion
       - Summarize findings
       - Present key takeaways
       - Suggest additional resources

    Ensure your response is:
    - Well-researched and accurate
    - Clearly structured
    - Comprehensive yet concise
    - Properly sourced
    - Objective and balanced
    """
    
    # Get response from LLM
    llm = get_llm_by_type("basic")
    ai_response = llm.invoke(prompt_template)
    
    # Update state with new messages
    updated_messages = state["messages"] + [AIMessage(content=ai_response)]
    
    return {
        "messages": updated_messages,
        "next_step": "reporter_agent"
    }
    
    

