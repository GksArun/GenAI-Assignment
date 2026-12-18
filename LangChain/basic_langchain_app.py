import os
import streamlit as st
from dotenv import load_dotenv
from langchain_community.chat_message_histories import StreamlitChatMessageHistory
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_openai import ChatOpenAI

load_dotenv()

st.set_page_config(page_title="Nutrition Assistant", page_icon="🥗")
st.title("🥗 Nutrition Assistant")

# Step 1: Check if OPENAI_API_KEY is set in the environment
if not os.getenv("OPENAI_API_KEY"):
    st.error("Missing OPENAI_API_KEY in .env")
    st.stop()

# Sidebar controls (replaces the CLI 'reset' command)
session_id = st.sidebar.text_input("Session ID", value="breakfast-session-1")
history = StreamlitChatMessageHistory(key=f"langchain_messages_{session_id}")

if st.sidebar.button("Reset Conversation"):
    history.clear()
    st.rerun()

# Step 2: Initialize the ChatOpenAI model
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

# Step 3: Create a ChatPromptTemplate with system rules, chat history, and current input
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a practical nutrition assistant. Keep answers concise and remember "
        "any count or dietary constraints mentioned earlier in the conversation."
        "each answer should be less than 40 words",
    ),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{input}"),
])

parser = StrOutputParser()

# Step 4: Create a chain by combining the prompt, model, and parser
chain = prompt | llm | parser

# Step 5: Wrap chain with Streamlit-backed per-session memory
chat_with_memory = RunnableWithMessageHistory(
    chain,
    lambda sid: StreamlitChatMessageHistory(key=f"langchain_messages_{sid}"),
    input_messages_key="input",
    history_messages_key="history",
)

# Step 6: Render existing messages on every rerun
for msg in history.messages:
    role = "assistant" if msg.type == "ai" else "user"
    with st.chat_message(role):
        st.markdown(msg.content)

# Step 7: Handle new user input with live streaming
user_msg = st.chat_input("Ask for healthy breakfast ideas or follow-ups...")

if user_msg:
    with st.chat_message("user"):
        st.markdown(user_msg)

    config = {"configurable": {"session_id": session_id}}
    with st.chat_message("assistant"):
        st.write_stream(
            chat_with_memory.stream({"input": user_msg}, config=config)
        )