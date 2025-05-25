from langchain_community.tools import SeleniumBrowserTool

class WebBrowserTool:
    def __init__(self):
        self.browser_tool = SeleniumBrowserTool()

    def browse_web(self, url: str) -> str:
        """Uses Selenium to fetch content from the given URL."""
        try:
            return self.browser_tool.run(url)
        except Exception as e:
            return f"Error browsing {url}: {str(e)}"


if __name__ == "__main__":
    web_browser_tool = WebBrowserTool()
    print(web_browser_tool.browse_web("https://en.wikipedia.org/wiki/Artificial_intelligence"))
