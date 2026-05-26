"""
MiMo Chat - Conversational AI Chatbot powered by Xiaomi MiMo
Streamlit-based chat UI with streaming responses and message history.
"""

import os
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# ── Config ──────────────────────────────────────────────────────────
API_KEY = os.getenv("MIMO_API_KEY", "")
BASE_URL = os.getenv("MIMO_BASE_URL", "https://api.xiaomimo.com/v1")
MODEL = os.getenv("MIMO_MODEL", "mimopro/mimo-v2.5")
SYSTEM_PROMPT = os.getenv(
    "MIMO_SYSTEM_PROMPT",
    "You are MiMo, a helpful, friendly, and knowledgeable AI assistant created by Xiaomi. "
    "You provide clear, accurate, and well-structured answers."
)

client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

# ── Streamlit Page Setup ────────────────────────────────────────────
st.set_page_config(page_title="MiMo Chat", page_icon="🤖", layout="wide")

st.markdown("""
<style>
    .stChatMessage { border-radius: 12px; }
    .block-container { padding-top: 2rem; }
</style>
""", unsafe_allow_html=True)

st.title("🤖 MiMo Chat")
st.caption("Conversational AI powered by Xiaomi MiMo · Streaming responses")

# ── Sidebar ─────────────────────────────────────────────────────────
with st.sidebar:
    st.header("⚙️ Settings")
    temperature = st.slider("Temperature", 0.0, 2.0, 0.7, 0.1)
    max_tokens = st.slider("Max tokens", 64, 4096, 1024, 64)
    model = st.selectbox("Model", ["mimopro/mimo-v2.5", "mimopro/mimo-v2-omni"], index=0)
    if st.button("🗑️ Clear chat"):
        st.session_state.messages = []
        st.rerun()

# ── Session State ───────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "system", "content": SYSTEM_PROMPT}]

# ── Display History ─────────────────────────────────────────────────
for msg in st.session_state.messages:
    if msg["role"] != "system":
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

# ── Chat Input & Streaming Response ─────────────────────────────────
if prompt := st.chat_input("Ask MiMo anything..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        try:
            stream = client.chat.completions.create(
                model=model,
                messages=st.session_state.messages,
                temperature=temperature,
                max_tokens=max_tokens,
                stream=True,
            )
            for chunk in stream:
                if chunk.choices and chunk.choices[0].delta.content:
                    full_response += chunk.choices[0].delta.content
                    message_placeholder.markdown(full_response + "▌")
            message_placeholder.markdown(full_response)
        except Exception as e:
            full_response = f"⚠️ Error: {e}"
            message_placeholder.error(full_response)

    st.session_state.messages.append({"role": "assistant", "content": full_response})
