import logging
import subprocess
from typing import Annotated
from langchain_core.tools import tool

# Configure logger
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@tool
def bash_tool(
    cmd: Annotated[str, "The bash command to be executed."]
) -> str:
    """
    Executes a Bash command and returns its output or error message.

    Parameters:
    - cmd: A string representing the Bash command to execute.

    Returns:
    - A string containing the command output or an error message.
    """
    logger.info(f"Executing Bash Command: {cmd}")
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            check=True,
            text=True,
            capture_output=True
        )
        logger.info("Command executed successfully.")
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        error_message = (
            f"Command failed with exit code {e.returncode}.\n"
            f"Stdout: {e.stdout}\nStderr: {e.stderr}"
        )
        logger.error(error_message)
        return error_message
    except Exception as e:
        error_message = f"Unexpected error executing command: {str(e)}"
        logger.error(error_message)
        return error_message

if __name__ == "__main__":
    # Example: Replace this with your actual command
    command = "uv run web_browser.py"
    result = bash_tool.invoke(command)
    print(result)
