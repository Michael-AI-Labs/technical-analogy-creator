import streamlit as st
import requests

st.title("Technical Analogy Creator")

technical_issue = st.text_area(
    "Enter a technical topic"
)

if st.button("Generate Analogy"):

    response = requests.post(
        "http://127.0.0.1:8000/analogy",
        json={
            "technical_issue": technical_issue
        }
    )

    data = response.json()

    st.write(data)