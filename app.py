import streamlit as st
from chat import chat_response

st.title("Context-Aware Study Assistant")

user_input = st.chat_input("Ask something...")

if user_input:
    reply = chat_response(user_input)
    st.write(reply)
