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
    "Enter a technical topic",
    height=100
)

if st.button("Generate Analogy"):

    with st.spinner("Generating analogy..."):
        try:
            response = requests.post(
                "http://127.0.0.1:8000/analogy",
                json={
                    "technical_issue": technical_issue,
                    "mode": mode
                },
                timeout=60
            )

            if response.status_code == 200:
                data = response.json()

                st.divider()
                st.subheader("Generated Analogy")
                st.markdown(data["analogy"])

            else:
                st.error(f"API error: {response.status_code}")
                st.write(response.json().get("detail", response.text))

        except requests.exceptions.RequestException as error:
            st.error("Could not connect to the backend API.")
            st.write(error)