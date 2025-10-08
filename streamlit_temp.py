import streamlit as st
import requests

# --- Page Setup ---
st.set_page_config(page_title="Chatbot", page_icon="💬", layout="centered")

st.title("💬 AI Chatbot")

# --- Initialize Chat History ---
if "messages" not in st.session_state:
    st.session_state["messages"] = []

# --- Chat Display Area ---
for message in st.session_state["messages"]:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- User Input ---
if user_input := st.chat_input("Type your message..."):
    # Display user message
    st.session_state["messages"].append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # --- Send to Backend API ---
    try:
        # Replace with your actual FastAPI endpoint
        response = requests.post("http://127.0.0.1:8000/chat", json={"message": user_input})
        bot_reply = response.json().get("reply", "⚠️ Error: No response from server.")
    except Exception as e:
        bot_reply = f"⚠️ Connection error: {e}"

    # Display assistant message
    with st.chat_message("assistant"):
        st.markdown(bot_reply)

    # Save assistant message in history
    st.session_state["messages"].append({"role": "assistant", "content": bot_reply})

