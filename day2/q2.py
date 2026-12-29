import requests
import streamlit as st

st.title("Weather Forecast App")

city = st.text_input("Enter city name:")

if st.button("Get Weather"):

    if city:

        WEATHER_URL = "https://api.openweathermap.org/data/2.5/forecast"

        weather_params = {
            "q": city,
            "appid": "58fed98a4c74ad60604c7f250f07db8c",
            "units": "metric"
        }

        try:
            resp = requests.get(WEATHER_URL, params=weather_params)
            resp.raise_for_status()

            result = resp.json()

            st.subheader("Weather Forecast for " + city)

            for item in result["list"][:8]:

                st.write("Date and Time:", item["dt_txt"])
                st.write("Temperature:", item["main"]["temp"], "°C")
                st.write("Feels Like:", item["main"]["feels_like"], "°C")
                st.write("Humidity:", item["main"]["humidity"], "%")
                st.write("Weather:", item["weather"][0]["description"])
                st.write("Wind Speed:", item["wind"]["speed"], "m/s")

                st.divider()

        except Exception as err:
            st.error("ERROR: " + str(err))

    else:
        st.warning("Please enter a city name.")