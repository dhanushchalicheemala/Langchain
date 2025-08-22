from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_ollama import OllamaLLM


import streamlit as st
import os
from dotenv import load_dotenv


load_dotenv() 
#langsmith_tracing
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")
##os.environ["LANGSMITH_ENDPOINT"] = "https://api.smith.langchain.com"


##prompt template

prompt = ChatPromptTemplate.from_messages(
    [
        ("system","you are a simple chat bot answer teh user query"),
        ("user","{query}")
    ]
)

##streamlit app

st.title("Simple chat bot using Gemma 3 and Langchain")
query = st.text_input("Enter your query")

#call llm

llm  = OllamaLLM(model = "gemma3:4b")
outparser = StrOutputParser()

chain = prompt | llm | outparser

if query:
    st.write(chain.invoke({'query': query}))

