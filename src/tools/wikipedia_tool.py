from langchain.tools import BaseTool
from langchain.tools import WikipediaQueryRun
from langchain.utilities import WikipediaAPIWrapper

class WikipediaTool(BaseTool):
    name: str = "wikipedia"
    description: str = "Wikipedia tool"

    def _run(self, instruction: str) -> str:
        # Initialize the Wikipedia API wrapper
        wiki_wrapper = WikipediaAPIWrapper()

        # Create the Wikipedia tool
        wikipedia_tool = WikipediaQueryRun(api_wrapper=wiki_wrapper)

        response = wikipedia_tool.invoke(instruction)
        return response

    async def _arun(self, instruction: str) -> str:
        return self._run(instruction)

wikipedia_tool = WikipediaTool()
print(wikipedia_tool.name, wikipedia_tool.description)
print(wikipedia_tool.invoke("What is the capital of France?"))




