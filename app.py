import os
import streamlit as st

from dotenv import load_dotenv
from openai import OpenAI

# -----------------------------
# Load Environment Variables
# -----------------------------
load_dotenv()

# -----------------------------
# Azure OpenAI Client
# -----------------------------
client = OpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    base_url=os.getenv("AZURE_OPENAI_ENDPOINT")
)

MODEL_DEPLOYMENT = os.getenv("MODEL_DEPLOYMENT")

# -----------------------------
# System Prompt
# -----------------------------
SYSTEM_PROMPT = """
You are Margie's Travel Assistant.

Your responsibilities:

- Recommend destinations
- Suggest hotels
- Explain travel packages
- Search travel brochures
- Search the web for current travel information
- Help users plan vacations

Always be professional, friendly and helpful.

Use brochure information when discussing
Margie's Travel services.

Use web search for current events,
festivals, weather, and destination updates.
"""

# -----------------------------
# Page Setup
# -----------------------------
st.set_page_config(
    page_title="Margie's Travel Assistant",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 Margie's Travel Assistant")

st.write(
    "Ask questions about destinations, hotels, travel packages, and activities."
)

# -----------------------------
# Session State
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "response_id" not in st.session_state:
    st.session_state.response_id = None

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("Popular Questions")

example_questions = [
    "What's happening in New York next month?",
    "Suggest 5 attractions in London",
    "What hotels are available in San Francisco?",
    "Plan a 5-day New York trip"
]

for q in example_questions:
    if st.sidebar.button(q):
        st.session_state.prompt = q

# -----------------------------
# Chat History
# -----------------------------
for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):

        st.markdown(msg["content"])

# -----------------------------
# User Input
# -----------------------------
prompt = st.chat_input(
    "Ask a travel question..."
)

if prompt:

    st.chat_message("user").markdown(prompt)

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("assistant"):

        with st.spinner("Searching destinations..."):

            try:

                response = client.responses.create(

                    model=MODEL_DEPLOYMENT,

                    instructions=SYSTEM_PROMPT,

                    input=prompt,

                    previous_response_id=
                    st.session_state.response_id,

                    tools=[
                        {
                            "type": "web_search"
                        }
                    ]
                )

                answer = response.output_text

                st.markdown(answer)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": answer
                    }
                )

                st.session_state.response_id = response.id

            except Exception as ex:

                st.error(
                    f"Error: {str(ex)}"
                )