import os
import streamlit as st
from langchain.chat_models import init_chat_model

LLM = "groq:openai/gpt-oss-20b"
llm = init_chat_model(LLM, api_key=os.getenv("GROQ_API_KEY"))

st.title("Text File Question Answering")

# Upload text file
file = st.file_uploader("Upload Text File", type=["txt"])

if file:

    # Read text file
    context = file.read().decode("utf-8")

    st.subheader("File Content")
    st.write(context)

    question = st.text_input("Ask a question about the text:")

    if st.button("Submit"):

        if question:

            prompt = f"""
            You are a helpful assistant.

            Answer the user question only using the given text context.

            Do not use your outside knowledge.
            If the answer is not available in the context,
            reply exactly:
            Answer not found in the provided text.

            Context:
            {context}

            User Question:
            {question}
            """

            answer = llm.invoke(prompt)

            st.subheader("Answer")
            st.write(answer.content)

        else:
            st.warning("Please enter a question.")