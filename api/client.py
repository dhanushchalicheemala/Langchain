import requests
import streamlit as st

def get_openai_response(text_input):
    response = requests.post(
        "http://localhost:8000/openai_BP/invoke",
        json ={'input':{"topic":text_input}}
    )
    return response.json()["output"]["content"]

def get_ollama_response(text_input):
    response = requests.post(
        "http://localhost:8000/ollama/invoke",
        json ={'input':{"topic":text_input}}

    )
    return response.json()["output"]

st.title("Use different models using Langserve and FastAPI")
text1=st.text_input("Enter a topic to create a business plan on ")
text2=st.text_input("Enter a topic to create a to do list on ")

if st.button("Get response"):
    st.write(get_openai_response(text1))
    st.write(get_ollama_response(text2))