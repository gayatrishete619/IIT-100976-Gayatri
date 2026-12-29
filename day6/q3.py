import os
import streamlit as st
import requests
from langchain.chat_models import init_chat_model

def get_weather(city):

    WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"

    weather_params = {
        "q": city,
        "appid": os.getenv("OPENWEATHER_API_KEY"),
        "units": "metric"
    }

    try:
        resp = requests.get(WEATHER_URL, weather_params)
        resp.raise_for_status()
        return resp.text

    except Exception as err:
        return "ERROR: " + str(err)


LLM = "groq:openai/gpt-oss-20b"
llm = init_chat_model(LLM, api_key=os.getenv("GROQ_API_KEY"))

st.title("Weather Assistant")

city = st.text_input("Enter city:")

if st.button("Get Weather"):

    if city:

        weather = get_weather(city)

        if weather.startswith("ERROR:"):
            st.error(weather)

        else:
            st.subheader("Current Weather")
            st.write(weather)

            question = "Explain the current weather conditions."

            prompt = f"""
            You are a helpful assistant.
            Answer the user question based on given weather details.
            Explain the weather in simple English.

            City: {city}
            Current Weather: {weather}

            User Question: {question}
            """

            answer = llm.invoke(prompt)

            st.subheader("Weather Explanation")
            st.write(answer.content)

    else:
        st.warning("Please enter a city name.")