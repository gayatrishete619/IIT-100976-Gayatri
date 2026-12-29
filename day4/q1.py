
import requests
import json
import os
import time

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_LLM = "openai/gpt-oss-20b"

OLLAMA_URL = "http://127.0.0.1:11434/v1/chat/completions"
OLLAMA_API_KEY = "dummy-key"
OLLAMA_LLM = "deepseek-r1:1.5b"

while True:

    question = input("Ask any question: ")

    if question == "exit":
        break

    req_body = {
        "model": GROQ_LLM,
        "messages": [
            {
                "role": "user",
                "content": question
            }
        ]
    }

    req_headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {GROQ_API_KEY}"
    }

    try:
        start = time.time()

        response = requests.post(
            GROQ_URL,
            data=json.dumps(req_body),
            headers=req_headers
        )

        response.raise_for_status()
        result = response.json()
        groq_answer = result["choices"][0]["message"]["content"]

        groq_time = time.time() - start

        print("\nGROQ ANSWER:")
        print(groq_answer)
        print("Groq Time:", round(groq_time, 2), "seconds")

    except Exception as err:
        print("GROQ ERROR:", err)

    # Ollama Request

    req_body = {
        "model": OLLAMA_LLM,
        "messages": [
            {
                "role": "user",
                "content": question
            }
        ]
    }

    req_headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {OLLAMA_API_KEY}"
    }

    try:
        start = time.time()

        response = requests.post(
            OLLAMA_URL,
            data=json.dumps(req_body),
            headers=req_headers
        )

        response.raise_for_status()
        result = response.json()
        ollama_answer = result["choices"][0]["message"]["content"]

        ollama_time = time.time() - start

        print("\nOLLAMA ANSWER:")
        print(ollama_answer)
        print("Ollama Time:", round(ollama_time, 2), "seconds")

        print("\nSPEED COMPARISON")

        if groq_time < ollama_time:
            print("Groq is faster")
        else:
            print("Ollama is faster")

    except Exception as err:
        print("OLLAMA ERROR:", err)
