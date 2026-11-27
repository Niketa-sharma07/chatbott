import os
from dotenv import load_dotenv
import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

st.set_page_config(page_title="DSA Mentor Chatbot", page_icon="💻")
st.title("💻 DSA Mentor Chatbot")
st.caption("DSA doubts, dry runs, aur code ke liye apna mentor")

if not api_key:
    st.error("GOOGLE_API_KEY nahi mili! Apni .env file check karo.")
    st.stop()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key=api_key,
    temperature=0.3,
)

SYSTEM_PROMPT = """You are an expert DSA (Data Structures and Algorithms) tutor.
For every DSA question:
1. Explain the intuition/approach clearly in simple Hindi + English mix.
2. Provide a step-by-step dry run on a small example.
3. Give clean, well-commented code.
4. Mention Time Complexity and Space Complexity at the end.
If the topic is unrelated to DSA or programming, politely steer back to DSA."""

if "chat_history" not in st.session_state:
    st.session_state.chat_history = [SystemMessage(content=SYSTEM_PROMPT)]

with st.sidebar:
    st.header("Options")
    if st.button("Clear Chat"):
        st.session_state.chat_history = [SystemMessage(content=SYSTEM_PROMPT)]
        st.rerun()

for msg in st.session_state.chat_history:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.write(msg.content)
    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant"):
            st.write(msg.content)

user_query = st.chat_input("DSA ka koi question puchho...")

if user_query:
    st.session_state.chat_history.append(HumanMessage(content=user_query))
    with st.chat_message("user"):
        st.write(user_query)

    with st.chat_message("assistant"):
        with st.spinner("Soch raha hoon..."):
            response = llm.invoke(st.session_state.chat_history)
            st.write(response.content)

    st.session_state.chat_history.append(AIMessage(content=response.content))
