# Wikipedia Search Agent

This is a simple agent built with LangGraph that can search Wikipedia for information and maintain conversation state.

## Setup

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

2. Create a `.env` file in the root directory and add your Google API key:
```
GOOGLE_API_KEY=your_google_api_key_here
```

## Usage

Run the agent using:
```bash
python testing/main.py
```

The agent will process the example query about artificial intelligence. You can modify the query in the `main.py` file to search for different topics.

## Features

- Wikipedia search capability using LangChain tools
- State management using LangGraph
- Conversation history tracking
- Powered by Google's Gemini Pro model
- Simple and extensible architecture

## How it Works

The agent uses a state graph with two main nodes:
1. LLM node: Processes the input using Gemini Pro and decides when to use the Wikipedia tool
2. Tools node: Executes the Wikipedia search when needed

The state maintains the conversation history and determines the next action to take. The workflow follows this pattern:
1. START → LLM: Initial processing of the input
2. LLM → Tools: When Wikipedia search is needed
3. Tools → LLM: Processing the search results
4. LLM → END: Final response generation

