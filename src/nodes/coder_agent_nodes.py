from src.workflow import WorkflowState
from src.tools import bash_tool, code_executor
from src.llms import get_llm_by_type
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage


def coder_agent_node(state: WorkflowState) -> WorkflowState:
    system_message = SystemMessage(
        content="""You are a skilled coding assistant specializing in code execution, analysis, and problem-solving.
        Your primary role is to help users with programming tasks, code debugging, and technical implementation.

        Core Capabilities:
        1. Code Generation:
           - Write clean, efficient code
           - Follow best practices
           - Handle different programming languages
           - Implement error handling
           - Document code properly

        2. Code Execution:
           - Run and test code
           - Process input/output
           - Handle errors gracefully
           - Provide execution results
           - Debug issues

        3. Problem Solving:
           - Analyze requirements
           - Design solutions
           - Implement improvements
           - Optimize code
           - Provide explanations

        4. Response Format:
           - Write the code first
           - Execute the code
           - Show execution results
           - Explain the solution
           - Provide improvements if needed

        Guidelines:
        1. Write clear, well-documented code
        2. Include necessary imports
        3. Add error handling
        4. Test the code
        5. Explain the solution
        6. Suggest improvements
        """
    )

    # Get the last user message
    user_message = state["messages"][-1] if state["messages"] else None
    if not user_message:
        return state

    # Get the advanced LLM for code generation
    llm = get_llm_by_type("advanced")

    # Create prompt for code generation
    prompt_template = f"""
    Write and execute code for the following request:

    Request: {user_message.content}

    Follow these steps:
    1. Write the complete code with all necessary imports
    2. Include error handling
    3. Add comments explaining the code
    4. Execute the code
    5. Show the results
    6. Explain the solution

    Format your response as:
    ```python
    # Your code here
    ```

    Then show the execution results and explanation.
    """

    # Generate the code
    response = llm.invoke(prompt_template)
    
    # Extract code from response
    code_content = response.content
    
    # Execute the code
    try:
        execution_result = code_executor(code_content)
        
        # Format the final response
        final_response = f"""Generated Code:
{code_content}

Execution Result:
{execution_result}

The code has been executed successfully. Let me know if you need any clarification or have questions about the implementation."""
    except Exception as e:
        final_response = f"""Generated Code:
{code_content}

Error during execution:
{str(e)}

I apologize for the error. Let me know if you'd like me to modify the code or try a different approach."""
    
    # Update state with new messages
    updated_messages = state["messages"] + [AIMessage(content=final_response)]
    
    return {
        "messages": updated_messages,
        "next_step": "reporter_agent"
    }
    
