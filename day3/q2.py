
import streamlit as st
import requests

st.title("Weather Application")

if "login" not in st.session_state:
    st.session_state.login = False

if "thanks" not in st.session_state:
    st.session_state.thanks = False

if not st.session_state.login:

    if st.session_state.thanks:
        st.success("Thank you for using our application!")
        st.session_state.thanks = False

    st.subheader("Login Form")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == password and username != "":
            st.session_state.login = True
            st.success("Login Successful!")
            st.rerun()
        else:
            st.error("Invalid Username or Password")

else:
    st.subheader("Weather Information")

    city = st.text_input("Enter City Name")

    if st.button("Get Weather"):

        if city:

            geo_url = "https://geocoding-api.open-meteo.com/v1/search"

            geo_params = {
                "name": city,
                "count": 1
            }

            geo_response = requests.get(
                geo_url, params=geo_params
            )

            geo_data = geo_response.json()

            if "results" in geo_data:

                latitude = geo_data["results"][0]["latitude"]
                longitude = geo_data["results"][0]["longitude"]

                weather_url = "https://api.open-meteo.com/v1/forecast"

                weather_params = {
                    "latitude": latitude,
                    "longitude": longitude,
                    "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"
                }

                response = requests.get(
                    weather_url, params=weather_params
                )

                weather = response.json()["current"]

                st.write("City:", city)
                st.write("Temperature:",
                    weather["temperature_2m"], "°C")
                st.write("Humidity:",
                    weather["relative_humidity_2m"], "%")
                st.write("Wind Speed:",
                        weather["wind_speed_10m"], "km/h")

            else:
                st.error("City not found")

        else:
            st.warning("Please enter city name")

    if st.button("Logout"):
        st.session_state.login = False
        st.session_state.thanks = True
        st.rerun()
