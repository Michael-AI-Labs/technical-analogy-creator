import streamlit as st
import requests

st.title("Technical Analogy Creator")

mode = st.selectbox(
    "Analogy Mode",
    [
        "Beginner",
        "Developer",
        "Architecture",
        "Executive",
        "Story"
    ]
)

technical_issue = st.text_area(
    "Enter a technical topic"
)

if st.button("Generate Analogy"):

    response = requests.post(
        "http://127.0.0.1:8000/analogy",
        json={"technical_issue": technical_issue, "mode": mode}
    )

    if response.status_code == 200:
        data = response.json()
        st.markdown(data["analogy"])
    else:
        st.error(f"API error: {response.status_code}")
        st.text(response.text)