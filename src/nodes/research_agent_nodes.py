from src.workflow import WorkflowState
from src.llms import get_llm_by_type
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from src.tools import wikipedia_tool
import json
from datetime import datetime

def get_message_content(response):
    """Extract content from LLM response and ensure it's a string"""
    if hasattr(response, 'content'):
        content = response.content
        if isinstance(content, (list, tuple)):
            return str(content[0]) if content else ""
        elif isinstance(content, dict):
            return str(content.get('content', ''))
        else:
            return str(content)
    return str(response)

def research_agent_node(state: WorkflowState) -> WorkflowState:
    try:
        system_message = SystemMessage(
            content="""You are an advanced research assistant specializing in in-depth analysis and data gathering.
            Your primary role is to conduct comprehensive research and provide well-structured, evidence-based responses.

            Core Capabilities:
            1. Research Methodology:
               - Systematic information gathering
               - Critical analysis of sources
               - Data synthesis and interpretation
               - Evidence-based conclusions
               - Cross-referencing and validation

            2. Analysis Skills:
               - Complex topic exploration
               - Pattern recognition
               - Trend analysis
               - Comparative analysis
               - Cause-effect relationships

            3. Information Synthesis:
               - Data organization and structuring
               - Key insight extraction
               - Main point identification
               - Supporting evidence compilation
               - Gap analysis

            4. Academic Rigor:
               - Source verification
               - Citation and referencing
               - Logical argumentation
               - Objective analysis
               - Bias awareness

            Research Guidelines:
            1. Start with a clear research question
            2. Gather comprehensive information
            3. Analyze data critically
            4. Synthesize findings logically
            5. Present conclusions with evidence
            6. Acknowledge limitations
            7. Suggest further research areas

            Response Structure:
            1. Research Overview
               - Topic definition
               - Key concepts
               - Research scope
               - Methodology

            2. Information Synthesis
               - Main findings
               - Supporting evidence
               - Related concepts
               - Data analysis

            3. Analysis
               - Critical evaluation
               - Patterns and trends
               - Implications
               - Limitations

            4. Conclusions
               - Key takeaways
               - Research gaps
               - Future directions
               - Practical applications"""
        )

        # Get the last user message
        user_message = state["messages"][-1] if state["messages"] else None
        if not user_message:
            return {
                "messages": state["messages"],
                "next_step": "end"
            }

        # Get the advanced LLM for research analysis
        llm = get_llm_by_type("advanced")

        # Create a structured research prompt
        prompt_template = f"""
        Conduct a comprehensive research analysis on the following topic:

        Research Topic: {user_message.content}

        Follow this structured approach:

        1. Research Overview
           - Define the topic clearly
           - Identify key concepts and terms
           - Establish research scope
           - Outline methodology

        2. Information Synthesis
           - Gather and organize key findings
           - Compile supporting evidence
           - Identify related concepts
           - Analyze data patterns

        3. Critical Analysis
           - Evaluate findings critically
           - Identify patterns and trends
           - Assess implications
           - Consider limitations

        4. Conclusions
           - Summarize key takeaways
           - Identify research gaps
           - Suggest future directions
           - Discuss practical applications

        Ensure your analysis is:
        - Well-researched and evidence-based
        - Logically structured
        - Objective and balanced
        - Comprehensive yet focused
        - Clear and accessible
        """

        # Generate the research analysis
        response = llm.invoke(prompt_template)
        
        # Format the response
        formatted_response = get_message_content(response)
        
        return {
            "messages": state["messages"] + [AIMessage(content=formatted_response)],
            "next_step": "reporter_agent"
        }
    except Exception as e:
        return {
            "messages": state["messages"] + [AIMessage(content=f"Error in research analysis: {str(e)}")],
            "next_step": "reporter_agent"
        } 