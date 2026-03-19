import os
from dotenv import load_dotenv

# Setup API Keys
load_dotenv()
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
TAVILY_API_KEY = os.environ.get("TAVILY_API_KEY")
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")

# Setup LLM & Tools
from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_tavily import TavilySearch


# Setup LANGGRAPH Agent
from langgraph.prebuilt import create_react_agent


def parse_agent_response(content):
    """Cleans up messy outputs, especially from Gemini."""
    if isinstance(content, list):

        return " ".join(
            [
                block["text"]
                for block in content
                if isinstance(block, dict) and block.get("type") == "text"
            ]
        )
    return str(content)


def get_response_from_ai_agent(llm_id, query, allow_search, system_prompt, provider):
    if provider == "Groq":
        llm = ChatGroq(model=llm_id)
    elif provider == "Gemini":
        llm = ChatGoogleGenerativeAI(model=llm_id)
    else:
        return "Error: Invalid Provider"

    tools = [TavilySearch(max_results=2)] if allow_search else []

    # Create the LangGraph Agent
    agent = create_react_agent(
        model=llm,
        tools=tools,
        prompt=system_prompt,
    )

    # Format the query for LangGraph
    user_input = query[0] if isinstance(query, list) and len(query) > 0 else str(query)
    state = {"messages": [("user", user_input)]}

    response = agent.invoke(state)

    # Extract the raw content from the last AI message
    raw_content = response["messages"][-1].content

    return parse_agent_response(raw_content)
