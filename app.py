try:
    import streamlit as st
except ModuleNotFoundError:
    raise ModuleNotFoundError(
        "Required dependency 'streamlit' is not installed. Install it with 'pip install streamlit' and rerun."
    )

import google.generativeai as genai

st.set_page_config(
    page_title="Madhu's Chatbot",
    page_icon="🤖"
)

genai.configure(api_key=st.secrets['GOOGLE_API_KEY'])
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

