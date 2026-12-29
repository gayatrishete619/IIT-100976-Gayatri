
import streamlit as st
import pandas as pd
from datetime import datetime
import os

st.title("CSV Management System")


if not os.path.exists("users.csv"):
    pd.DataFrame(
        columns=["userid", "username", "password"]
    ).to_csv("users.csv", index=False)

if not os.path.exists("userfiles.csv"):
    pd.DataFrame(
        columns=["userid", "filename", "datetime"]
    ).to_csv("userfiles.csv", index=False)


if "login" not in st.session_state:
    st.session_state.login = False

if "userid" not in st.session_state:
    st.session_state.userid = None

if "username" not in st.session_state:
    st.session_state.username = None


if not st.session_state.login:

    menu = st.sidebar.radio(
        "Menu",
        ["Home", "Login", "Register"]
    )

else:

    menu = st.sidebar.radio(
        "Menu",
        ["Explore CSV", "See history", "Logout"]
    )


if menu == "Home":

    st.header("Welcome")
    st.write("Please Login or Register to continue.")


elif menu == "Register":

    st.header("Register")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Register"):

        users = pd.read_csv("users.csv")

        if username == "" or password == "":
            st.error("Enter all details")

        elif username in users["username"].values:
            st.error("Username already exists")

        else:
            userid = len(users) + 1

            new_user = pd.DataFrame([{
                "userid": userid,
                "username": username,
                "password": password
            }])

            users = pd.concat(
                [users, new_user],
                ignore_index=True
            )

            users.to_csv("users.csv", index=False)

            st.success("Registration Successful!")

elif menu == "Login":

    st.header("Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):

        users = pd.read_csv("users.csv")

        user = users[
            (users["username"] == username) &
            (users["password"] == password)
        ]

        if not user.empty:

            st.session_state.login = True
            st.session_state.userid = int(
                user.iloc[0]["userid"]
            )
            st.session_state.username = username

            st.success("Login Successful!")
            st.rerun()

        else:
            st.error("Invalid Username or Password")


elif menu == "Explore CSV":

    st.header("Explore CSV")

    st.write("Welcome", st.session_state.username)

    uploaded_file = st.file_uploader(
        "Upload CSV File",
        type=["csv"]
    )

    if uploaded_file is not None:

        if st.button("Load CSV"):

            df = pd.read_csv(uploaded_file)

            st.subheader("CSV Data")
            st.dataframe(df)


            history = pd.read_csv("userfiles.csv")

            new_record = pd.DataFrame([{
                "userid": st.session_state.userid,
                "filename": uploaded_file.name,
                "datetime": datetime.now()
            }])

            history = pd.concat(
                [history, new_record],
                ignore_index=True
            )

            history.to_csv("userfiles.csv", index=False)

            st.success("File uploaded successfully!")


elif menu == "See history":

    st.header("Upload History")

    history = pd.read_csv("userfiles.csv")

    user_history = history[
        history["userid"] == st.session_state.userid
    ]

    if not user_history.empty:

        st.dataframe(user_history)

    else:
        st.info("No upload history available")


elif menu == "Logout":

    st.session_state.login = False
    st.session_state.userid = None
    st.session_state.username = None

    st.success("Thank you for using our application!")

    st.rerun()
