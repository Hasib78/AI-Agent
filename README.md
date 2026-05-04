# 🤖 Autonomous Multi-LLM Research Agent

A robust, full-stack AI Agent powered by **LangGraph**, **FastAPI**, and **Streamlit**. This agent supports multiple LLM providers (Groq, Gemini) and uses **Tavily Search** to provide real-time web data.

## 🚀 Live Demo
* [Frontend Application](https://ai-agent-a9vlohhpd37ezycvfmvbuf.streamlit.app/)
* [Backend API Docs](https://ai-agent-langgraph-0n9j.onrender.com/docs)


## 💡 Features
- **Stateful Reasoning:** Uses LangGraph's ReAct agent pattern for multi-step logic.
- **Multi-Model Support:** Easily switch between Llama 3.3, Gemini 2.5.
- **Web Search:** Integrated Tavily Search for real-time information retrieval.
- **FastAPI Backend:** High-performance API serving the agent logic.
- **Streamlit UI:** Intuitive dashboard for interacting with the AI.








<!-- Create a Virtual Environment: python -m venv venv

pip install -r requirements.txt

fastapi dev backend.py
streamlit run frontend.py

pip install -U langchain-tavily

python ai_agent.py 

BACKEND_URL = "https://ai-agent-langgraph-0n9j.onrender.com"
Deploy: uvicorn main:app --host 0.0.0.0 --port 10000 or
uvicorn backend:app --host 0.0.0.0 --port $PORT
PYTHON_VERSION = 3.12.6 - without this specific version it shows warning about the compatibility
-->
