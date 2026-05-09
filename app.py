try:
    import streamlit as st
except ModuleNotFoundError:
    raise ModuleNotFoundError(
        "Required dependency 'streamlit' is not installed. Install it with 'pip install streamlit' and rerun."
    )

import os

import google.generativeai as genai

st.set_page_config(
    page_title="Madhu's Chatbot",
    page_icon="🤖"
)

# Render will provide GOOGLE_API_KEY as an environment variable.
# For local dev, fall back to Streamlit secrets.
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    api_key = st.secrets.get("GOOGLE_API_KEY")

if not api_key:
    # Render expects GOOGLE_API_KEY to be set as an environment variable.
    # We raise a clear error so the app fails fast with an actionable message.
    raise RuntimeError(
        "Missing GOOGLE_API_KEY. On Render, add it under Environment Variables. (Local: set .streamlit/secrets.toml)"
    )


genai.configure(api_key=api_key)
model = genai.GenerativeModel("models/gemini-2.5-flash")

st.title("Madhu's Chatbot")
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Type your message here")
if prompt:
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Generating response..."):
            response = model.generate_content(prompt)
            ai_response = response.text

            st.write(ai_response)

            st.session_state.messages.append({
                "role": "assistant",
                "content": ai_response
            })

