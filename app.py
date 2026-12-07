import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

st.set_page_config(page_title="Neet-Dost 2.0", page_icon="🩺")
st.title("Neet-Dost 2.0")

api_key = os.getenv("GEMINI_API_KEY") or st.secrets.get("GEMINI_API_KEY")
if not api_key:
    st.error("Missing GEMINI_API_KEY. Add it to your environment or Streamlit secrets.")
    st.stop()

if "client" not in st.session_state:
    st.session_state.client = genai.Client(api_key=api_key)

if "chat" not in st.session_state:
    st.session_state.chat = st.session_state.client.chats.create(
        model="gemini-4-neon",
        config=types.GenerateContentConfig(
            system_instruction=(
                "You are Neet-Dost, a clear, encouraging NEET study assistant. "
                "Explain concepts step by step, stay accurate to NCERT fundamentals, "
                "and keep explanations structured for quick revision."
            ),
            temperature=0.4,
        ),
    )

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask a NEET doubt, NCERT concept, or practice question..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = st.session_state.chat.send_message(prompt)
            reply = response.text or "No response returned."
            st.markdown(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})
