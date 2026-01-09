import streamlit as st
import requests

st.set_page_config(page_title="Chatbot", page_icon="🤖")
st.title("🤖 AI Chatbot (Gemini)")

# Initialize chat memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
user_input = st.chat_input("Type your message...")

if user_input:
    # Show user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )
    with st.chat_message("user"):
        st.markdown(user_input)

    # Call backend
    response = requests.post(
        "http://127.0.0.1:8000/chat",
        json={"message": user_input}
    )

    # SAFE response handling
    if response.status_code == 200:
        try:
            data = response.json()
            bot_reply = data.get("reply", "No reply from backend")
        except Exception:
            bot_reply = "Backend returned invalid response"
    else:
        bot_reply = f"Server error: {response.status_code}"

    # Show bot reply
    st.session_state.messages.append(
        {"role": "assistant", "content": bot_reply}
    )
    with st.chat_message("assistant"):
        st.markdown(bot_reply)
