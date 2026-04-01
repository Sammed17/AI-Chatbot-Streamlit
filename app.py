import os
from dotenv import load_dotenv
import streamlit as st
from google import genai

# Load API
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# UI
st.set_page_config(page_title="Chatbot", page_icon="🤖")
st.title("Gemini Chatbot")
st.write("Ask me anything!")

# Session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show history
for message in st.session_state.messages:
    st.chat_message(message["role"]).markdown(message["content"])

# Input
user_input = st.chat_input("Type your message...")

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = client.models.generate_content(
                    model="gemini-2.0-flash",
                    contents=user_input
                )

                ai_message = response.text
                st.markdown(ai_message)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": ai_message
                })

            except Exception as e:
                st.error(f"Error: {str(e)}")
