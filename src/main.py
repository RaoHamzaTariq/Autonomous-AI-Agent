from src.workflow.graph import get_workflow
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from typing import Annotated    
from typing_extensions import TypedDict
from dotenv import load_dotenv
import os
from langgraph.types import interrupt, Command
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_community.tools import WikipediaQueryRun
from langchain_core.tools import InjectedToolCallId
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage, ToolMessage
from langgraph.checkpoint.memory import MemorySaver
from src.workflow import WorkflowState
from src.llms import get_llm_by_type
from src.tools import image_generator, wikipedia_tool, code_executor

# Load environment variables
load_dotenv()

# Get the workflow
workflow = get_workflow()

def run_agent(prompt:str,config):
    """Main function to run the agent with enhanced tool handling and user interactions"""
    # Get user input
    
    print("\n--- Agent Response ---")

    # Get the workflow
    workflow = get_workflow()

    # Run the workflow
    for chunk in workflow.stream(
        {"messages": [HumanMessage(content=prompt)], "next_step": "orchestrator"},
        config,
        stream_mode="updates"
    ):
        for node_name, node_output in chunk.items():
            if node_name in ["orchestrator", "general_agent", "research_agent", "browser_agent", "coder_agent", "reporter_agent"]:
                if "messages" in node_output and node_output["messages"]:
                    message = node_output["messages"][-1]
                    if hasattr(message, 'content') and message.content:
                        # Extract just the content string from the response
                        content = message.content
                        if isinstance(content, str):
                            # Remove any content= prefix if present
                            if content.startswith("content="):
                                content = content[8:]
                            print(f"{node_name}: {content}")
                    if hasattr(message, 'tool_calls') and message.tool_calls:
                        for tool_call in message.tool_calls:
                            print(f"Tool call: {tool_call['name']} with args: {tool_call['args']}")
            elif node_name == "image_generation_tool":
                if "messages" in node_output and node_output["messages"]:
                    for msg in node_output["messages"]:
                        if hasattr(msg, 'content'):
                            print(f"Tool result: {msg.content}")

    # Check if there are pending interrupts
    snapshot = workflow.get_state(config)
    
    if snapshot.next:
        # Handle different types of tool executions
        last_message = snapshot.values["messages"][-1]
        
        if hasattr(last_message, 'tool_calls') and last_message.tool_calls:
            for tool_call in last_message.tool_calls:
                tool_name = tool_call['name']
                
                if tool_name == 'image_generator':
                    # Handle image generation with user permission
                    user_input = input(f"\nDo you want to create an image with query: '{tool_call['args']['query']}'? (yes/no): ")
                    
                    if user_input.lower() == "yes":
                        new_prompt_input = input("Would you like to modify the prompt? If yes, enter new prompt (or press Enter to use original): ")
                        
                        resume_data = {"permission": "yes"}
                        if new_prompt_input.strip():
                            resume_data["new_prompt"] = new_prompt_input.strip()
                        
                        print("\n--- Resuming with permission ---")
                        for chunk in workflow.stream(
                            Command(resume=resume_data),
                            config,
                            stream_mode="updates"
                        ):
                            for node_name, node_output in chunk.items():
                                if node_name == "image_generation_tool" and "messages" in node_output:
                                    for msg in node_output["messages"]:
                                        print(f"Tool result: {msg.content}")
                    else:
                        print("\n--- Permission denied ---")
                        for chunk in workflow.stream(
                            Command(resume={"permission": "no"}),
                            config,
                            stream_mode="updates"
                        ):
                            for node_name, node_output in chunk.items():
                                if node_name == "image_generation_tool" and "messages" in node_output:
                                    for msg in node_output["messages"]:
                                        print(f"Tool result: {msg.content}")
                
                elif tool_name == 'code_executor':
                    # Handle code execution with user permission
                    user_input = input(f"\nDo you want to execute this code? (yes/no): ")
                    
                    if user_input.lower() == "yes":
                        print("\n--- Executing code ---")
                        for chunk in workflow.stream(
                            Command(resume={"permission": "yes"}),
                            config,
                            stream_mode="updates"
                        ):
                            for node_name, node_output in chunk.items():
                                if node_name == "coder_agent" and "messages" in node_output:
                                    for msg in node_output["messages"]:
                                        print(f"Execution result: {msg.content}")
                    else:
                        print("\n--- Code execution cancelled ---")
                        for chunk in workflow.stream(
                            Command(resume={"permission": "no"}),
                            config,
                            stream_mode="updates"
                        ):
                            for node_name, node_output in chunk.items():
                                if node_name == "coder_agent" and "messages" in node_output:
                                    for msg in node_output["messages"]:
                                        print(f"Status: {msg.content}")
                
                else:
                    # For other tools (like Wikipedia), continue without interruption
                    for chunk in workflow.stream(
                        Command(resume={}),
                        config,
                        stream_mode="updates"
                    ):
                        for node_name, node_output in chunk.items():
                            if node_name in ["browser_agent", "research_agent"] and "messages" in node_output:
                                for msg in node_output["messages"]:
                                    print(f"Tool result: {msg.content}")

if __name__ == "__main__":
    print("Welcome to the AI Assistant! Type 'exit' to quit.")
    while True:
        prompt = input("\nYou: ")
        if prompt.lower() == 'exit':
            print("Goodbye!")
            break
        config = {"configurable": {"thread_id": "1"}}
        print("\nAssistant: ", end="")
        run_agent(prompt, config)


