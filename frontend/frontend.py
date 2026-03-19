import os
import streamlit as st
import requests
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="LangGraph Agent", layout="wide")
st.title("AI Chatbot Agent 🤖")
st.write("Create and Interact with the AI Agent!")

system_prompt = st.text_area(
    "Define your AI Agent: ", height=70, placeholder="Type your system prompt here..."
)

MODEL_NAMES_GROQ = ["llama-3.3-70b-versatile"]
MODEL_NAMES_GEMINI = ["gemini-2.5-flash", "gemini-2.5-flash-lite"]

provider = st.radio("Select Provider:", ("Groq", "Gemini"))

if provider == "Groq":
    selected_model = st.selectbox("Select Groq Model:", MODEL_NAMES_GROQ)
elif provider == "Gemini":
    selected_model = st.selectbox("Select Gemini Model:", MODEL_NAMES_GEMINI)

allow_web_search = st.checkbox("Allow Web Search")
user_query = st.text_area("Enter your query: ", height=150, placeholder="Ask Anything!")

# Config API
# API_URL = "http://127.0.0.1:8000"
API_URL = os.getenv("BACKEND_URL", "http://127.0.0.1:8000")

if st.button("Ask Agent!"):
    if user_query.strip():
        payload = {
            "model_name": selected_model,
            "model_provider": provider,
            "system_prompt": system_prompt,
            "messages": [user_query],
            "allow_search": allow_web_search,
        }

        with st.spinner("Agent is thinking..."):
            try:
                response = requests.post(f"{API_URL}/chat/", json=payload)
                if response.status_code == 200:
                    response_data = response.json()
                    if "error" in response_data:
                        st.error(response_data["error"])
                    else:
                        st.subheader("Agent Response")
                        st.markdown(response_data["response"])
                else:
                    st.error(f"Backend Error: {response.status_code}")
            except requests.exceptions.ConnectionError:
                st.error(
                    "Failed to connect to backend. Is your FastAPI server running?"
                )
