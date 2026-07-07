import streamlit as st
import requests
import os

API_URL = "http://127.0.0.1:8000/agent"

st.set_page_config(
    page_title="Autonomous Document Agent",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Autonomous Document Agent")

request_text = st.text_area(
    "Enter your request",
    height=150,
    placeholder="Create a project proposal for an AI Resume Analyzer startup."
)

if st.button("Generate Document"):

    if request_text:

        with st.spinner("Agent is thinking..."):

            response = requests.post(
                API_URL,
                json={"request": request_text}
            )

            data = response.json()

        st.success("Document Generated Successfully!")

        st.subheader("📋 Execution Plan")

        for task in data["plan"]:
            st.write(
                f"✅ {task['task_name']}"
            )
            st.caption(
                task["description"]
            )

        if "review" in data:
            st.subheader("🧠 Reflection")
            st.write(data["review"])

        st.subheader("📄 Generated File")

        file_path = data["document_path"]

        if os.path.exists(file_path):
            with open(file_path, "rb") as file:
                st.download_button(
                    label="Download DOCX",
                    data=file,
                    file_name=os.path.basename(file_path),
                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                )