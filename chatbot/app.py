from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv() 
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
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

st.title("Simple chat bot using Openai and Langchain")
query = st.text_input("Enter your query")

#call open ai 

openai_model = ChatOpenAI(model = "gpt-3.5-turbo")
outparser = StrOutputParser()

chain = prompt | openai_model | outparser

if query:
    st.write(chain.invoke({'query': query}))

