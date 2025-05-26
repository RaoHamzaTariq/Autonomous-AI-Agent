from langgraph.graph import StateGraph, START, END
from typing import Dict, Any, List
from langchain_core.messages import HumanMessage, AIMessage
from .state import WorkflowState
from langgraph.prebuilt import ToolNode, tools_condition
from src.nodes import general_agent_node, orchestrator_node, browser_agent_node, coder_agent_node, reporter_agent_node, research_agent_node
import os
from langgraph.checkpoint.memory import MemorySaver
from src.tools import bash_tool, code_executor, wikipedia_tool, image_generator

def conditional_node(state: WorkflowState) -> str:
    """Determine the next node based on the state's next_step"""
    next_step = state.get("next_step")
    if not next_step:
        return "orchestrator"
    return next_step

def create_workflow_graph():
    # Create the workflow graph with state schema
    tools = [image_generator]
    workflow = StateGraph(state_schema=WorkflowState)
    
    # Add nodes for each agent
    workflow.add_node("orchestrator", orchestrator_node)
    workflow.add_node("browser_agent", browser_agent_node)
    workflow.add_node("coder_agent", coder_agent_node)
    workflow.add_node("reporter_agent", reporter_agent_node)
    workflow.add_node("research_agent", research_agent_node)
    workflow.add_node("general_agent", general_agent_node)

    # Add tool node
    workflow.add_node("image_generation_tool", ToolNode(tools))

    # Define the edges (transitions) between nodes
    # Start with orchestrator
    workflow.add_edge(START, "orchestrator")
    
    # Add conditional edges from orchestrator
    workflow.add_conditional_edges(
        "orchestrator",
        conditional_node,
        {
            "browser_agent": "browser_agent",
            "coder_agent": "coder_agent",
            "research_agent": "research_agent",
            "general_agent": "general_agent",
            "image_generation": "image_generation_tool"
        }
    )

    # Add edges from tool to general agent
    workflow.add_edge("image_generation_tool", "orchestrator")

    # Add edges from agents to reporter
    workflow.add_edge(["research_agent", "browser_agent"], "reporter_agent")
    
    # Add edges to end
    workflow.add_edge("reporter_agent", END)
    workflow.add_edge("general_agent", END)
    workflow.add_edge("coder_agent", END)

    # Create memory saver
    memory = MemorySaver()
    
    # Compile the workflow
    compiled_workflow = workflow.compile(checkpointer=memory)
    
    return compiled_workflow

def get_workflow():
    """
    Returns the configured and compiled workflow graph.
    """
    return create_workflow_graph()

def make_mermaid():
    # Create diagrams directory if it doesn't exist
    os.makedirs('diagrams', exist_ok=True)
    compiled_workflow = get_workflow()
    
    # Save the diagram as PNG
    try:
        png_data = compiled_workflow.get_graph().draw_mermaid_png()
        with open('diagrams/workflow_diagram.png', 'wb') as f:
            f.write(png_data)
        print("Workflow diagram saved to 'diagrams/workflow_diagram.png'")
    except Exception as e:
        print(f"Error saving diagram: {str(e)}")
        print("This requires some extra dependencies. Please install graphviz and pydot.")

if __name__ == "__main__":
    make_mermaid()