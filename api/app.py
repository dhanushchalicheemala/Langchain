from fastapi import FastAPI
from langchain.prompts import ChatPromptTemplate
from langchain.chat_models import ChatOpenAI
from langserve import add_routes
from langchain_ollama import OllamaLLM
import uvicorn
import os
from dotenv import load_dotenv

load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")

app=FastAPI(
    title = "Langchain Server",
    versiom = "1.0",
    description="A simple langchain Server"
)

add_routes(
    app,
    ChatOpenAI(),
    path = "/openai"
    )

openai_model = ChatOpenAI(model = "gpt-3.5-turbo")
llm  = OllamaLLM(model = "gemma3:4b")


prompt_openai = ChatPromptTemplate.from_template(
    "You are a helpful assistant to write a business plan for a startup for this {topic}"
)

prompt_ollama =ChatPromptTemplate.from_template(
    "You are a helpful assistant to write a To do list for a startup for this {topic}"
)

add_routes(
    app,
    prompt_openai | openai_model,
    path = "/openai_BP"
)

add_routes(
    app,
    prompt_ollama | llm,
    path = "/ollama"
)

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)