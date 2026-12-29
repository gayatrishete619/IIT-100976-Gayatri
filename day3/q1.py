
import streamlit as st
import pandas as pd
from pandasql import sqldf

st.title("CSV SQL Query Application")

uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader("Uploaded Data")
    st.dataframe(df)

    query = st.text_area(
        "Enter SQL Query",
        "SELECT * FROM df"
    )

    if st.button("Execute Query"):
        try:
            result = sqldf(query, {"df": df})
            st.subheader("Query Result")
            st.dataframe(result)
        except Exception as e:
            st.error(str(e))
