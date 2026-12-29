import os
import streamlit as st
from langchain.chat_models import init_chat_model

st.title("Sunbeam ChatBot")

choice = st.sidebar.radio("Select LLM", ["Groq", "LM Studio"])

if choice == "Groq":
    LLM = "groq:openai/gpt-oss-20b"
    llm = init_chat_model(LLM, api_key=os.getenv("GROQ_API_KEY"))
else:
    LLM = "local-model"
    llm = init_chat_model(
        LLM,
        model_provider="openai",
        base_url="http://localhost:1234/v1",
        api_key="lm-studio"
    )

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": "You are a helpful assistant. Talk to the point."
        }
    ]

for msg in st.session_state.messages:
    if msg["role"] == "user":
        with st.chat_message("user"):
            st.write(msg["content"])
    elif msg["role"] == "assistant":
        with st.chat_message("assistant"):
            st.write(msg["content"])

question = st.chat_input("Ask anything:")

if question:
    with st.chat_message("user"):
        st.write(question)

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    answer = llm.invoke(st.session_state.messages)

    with st.chat_message("assistant"):
        st.write(answer.content)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer.content
    })