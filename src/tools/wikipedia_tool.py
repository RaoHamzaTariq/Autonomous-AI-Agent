from langchain.tools import BaseTool
from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper


class WikipediaTool(BaseTool):
    name: str = "wikipedia"
    description: str = "Wikipedia tool"

    def _run(self, instruction: str) -> str:
        # Initialize the Wikipedia API wrapper with 2 results only
        wiki_wrapper = WikipediaAPIWrapper(top_k_results=2)

        # Create the Wikipedia query tool
        wikipedia_tool = WikipediaQueryRun(api_wrapper=wiki_wrapper)

        response = wikipedia_tool.invoke(instruction)
        return response

    async def _arun(self, instruction: str) -> str:
        return self._run(instruction)


wikipedia_tool = WikipediaTool()
# Test it
if __name__ == "__main__":
    print(wikipedia_tool.invoke("What is the capital of France?"))
