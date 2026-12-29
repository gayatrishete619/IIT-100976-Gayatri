import os
import streamlit as st
import pandas as pd
import pandasql as ps
from langchain.chat_models import init_chat_model

LLM = "groq:openai/gpt-oss-20b"
llm = init_chat_model(LLM, api_key=os.getenv("GROQ_API_KEY"))

st.title("CSV Data Assistant")

file = st.file_uploader("Upload CSV File", type=["csv"])

if file:
    df = pd.read_csv(file)

    st.subheader("Data")
    st.write(df)

    st.subheader("Schema")
    st.write(df.dtypes)

    question = st.text_input("Ask anything about this data:")

    if st.button("Submit"):
        if question:
            prompt = f"""
            You are a SQLite Database expert.
            Write SQL query to answer the user question.

            Table: data

            Schema:
            {df.dtypes}

            User Question: {question}

            Instructions:
            - Generate SQL query only in plain text format.
            - Do not use markdown.
            - If you cannot generate SQL query, output ERROR only.
            """

            try:
                sql = llm.invoke(prompt)

                if sql.content.strip() == "ERROR":
                    st.error("Unable to generate SQL query.")
                else:
                    query = sql.content.strip()

                    st.subheader("Generated SQL")
                    st.code(query, language="sql")

                    result = ps.sqldf(query, {"data": df})

                    st.subheader("Query Result")
                    st.write(result)

                    explain_prompt = f"""
                    You are a helpful assistant.
                    Explain the following SQL result in simple English.

                    User Question: {question}
                    SQL Result:
                    {result}

                    Give a simple and short explanation.
                    """

                    explanation = llm.invoke(explain_prompt)

                    st.subheader("Explanation")
                    st.write(explanation.content)

            except Exception as err:
                st.error("ERROR: " + str(err))