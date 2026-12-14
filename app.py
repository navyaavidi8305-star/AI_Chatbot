import streamlit as st
import requests
st.title("AI Chatbot")

st.divider()

with st.form("Question"):
    Qn = st.text_input("Question ",placeholder="Enter your Question here")
    button = st.form_submit_button("Get_Response")

    if button:
        payload = {
            "question":Qn
        }

        res = requests.post("http://127.0.0.1:8000/question_route", json=payload)
        st.write(res.json())


