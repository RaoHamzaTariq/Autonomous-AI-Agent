from typing import Annotated

from typing_extensions import TypedDict

from langgraph.graph import StateGraph, START
from langgraph.graph.message import add_messages

class WorkflowState(TypedDict):
    """Workflow state for the workflow engine."""
    messages: Annotated[list, add_messages]
    next_step: str

