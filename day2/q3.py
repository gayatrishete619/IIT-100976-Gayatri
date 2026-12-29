import streamlit as st
import requests
import os
from dotenv import load_env
load_env()

st.title("Our LLM Application")
st.subheader("Groq and Ollama")
st.sidebar.title("Select LLM")

llm_option = st.sidebar.radio(
    "Choose Model",
    ["Groq", "Ollama"]
)

question = st.text_input("Ask your Question:")

if st.button("Submit"):
    if question:

        try:

            if llm_option == "Groq":

                LLM_URL = "https://api.groq.com/openai/v1/chat/completions"
                LLM_API_KEY = os.getenv("GROQ_API_KEY")
                LLM = "openai/gpt-oss-20b"

                if not LLM_API_KEY:

                    st.error("Groq API key is missing..")
                else:
                    req_body = {

                        "model": LLM,
                        "Messages": [
                            {
                                "role":"user",
                                "content": question
                            }
                        ]
                    }

                    req_headers = {
                        "Content-Type": "application/json",
                        "Authorization": f"Bearer {LLM_API_KEY}"
                    }

                    response = requests.post(
                        LLM_URL,
                        json=req_body,
                        headers=req_headers,
                        timeout=60

                    )

                    response.raise_for_status()
                    result = response.json()
                    answer = result["choices"][0]["message"]["content"]

                    st.success("Groq Response")
                    st.write(answer)

            elif llm_option == "ollama":
                LLM_URL = "http://localhost:11434/api/chat"
                LLM = "llama3.2"

                req_body = {

                    "model": LLM,
                    "message": [
                        {
                            "role": "user",
                            "content" : question

                        }
                    ],
                    "stream": False
                } 

                response = requests.post(
                    LLM_URL,
                    JSON=req_body,
                    time_out=180
                )

                response.raise_for_status()

                result = response.json()
                answer = result["message"]["content"]

                st.success("Ollama Response")
                st.writer(answer)
        except Exception as err:
            st.error("ERROR:" + str(err))
    else:
        st.warning("Please enter a question.")
