from langchain.tools import BaseTool
from langchain.tools import WikipediaQueryRun
from langchain.utilities import WikipediaAPIWrapper

class BrowserTool(BaseTool):
    name: str = "browser"
    description: str = "Placeholder browser tool"

    def _run(self, instruction: str) -> str:
        # Initialize the Wikipedia API wrapper
        wiki_wrapper = WikipediaAPIWrapper()

        # Create the Wikipedia tool
        wikipedia_tool = WikipediaQueryRun(api_wrapper=wiki_wrapper)

        response = wikipedia_tool.invoke(instruction)
        return response.content

    async def _arun(self, instruction: str) -> str:
        return self._run(instruction)

browser_tool = BrowserTool()
print(browser_tool.name, browser_tool.description)
print(browser_tool.invoke("What is the capital of France?"))




