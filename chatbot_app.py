import streamlit as st
from chatbot import openai_response

st.title("Customer Feedback AI Chatbot")
user_query = st.text_input("Ask something about customer feedback:")
if user_query:
    st.write(openai_response(user_query))
