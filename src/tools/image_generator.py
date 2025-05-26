import os
import requests
from dotenv import load_dotenv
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
load_dotenv()

API_URL = "https://router.huggingface.co/hf-inference/models/black-forest-labs/FLUX.1-dev"

huggingface_api_key = os.getenv("HUGGING_FACE_API")
if not huggingface_api_key:
    raise ValueError("HUGGING_FACE_API environment variable not found. Please set it in your .env file or environment variables.")

authorization_token = f"Bearer {huggingface_api_key}"

headers = {
    "Authorization": authorization_token,
}

counter = 1

def make_image(user_prompt):

    def query(payload):
        response = requests.post(API_URL, headers=headers, json=payload)
        return response.content

    image_bytes = query({
        "inputs": user_prompt,
    })

    # You can access the image with PIL.Image for example
    import io
    from PIL import Image
    image = Image.open(io.BytesIO(image_bytes))
    image.show()
    image.save(f"E:/AI Agents/Autonomous AI Agent/src/diagrams/generated_image_{counter}.png")  # Saves the image as a PNG file
    print("Image saved as generated_image.png")


def image_generator(query: str, tool_call_id: Annotated[str, InjectedToolCallId]):
    """Make an image from a query.
    Args:
        query (str): The query to make an image from.
    Returns:
        Confirmation message that image was created.
    """
    # Request permission from user
    human_response = interrupt({"message": f"Do you want to create an image with query? (yes/no)"})
    
    if human_response and human_response.get("permission") == "yes":
        # If user wants to modify the prompt
        if human_response.get("new_prompt"):
            query = human_response["new_prompt"]
        
        # Uncomment when you have the make_image function
        make_image(query)
        
        # For now, simulate image creation
        print(f"Creating image with query: {query}")
        response = f"Image created successfully with query: '{query}'"
    else:
        response = "Image creation cancelled by user."
    
    return Command(
        update={
            "messages": [ToolMessage(
                content=response,
                tool_call_id=tool_call_id
            )]
        }
    )