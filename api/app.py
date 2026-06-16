from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from langserve import add_routes
from dotenv import load_dotenv
import uvicorn
import os

load_dotenv()
os.environ['GROQ_API_KEY'] = os.getenv("GROQ_API_KEY")

model = ChatGroq(model="openai/gpt-oss-120b")

prompt = ChatPromptTemplate.from_template("Tell me a joke about {topic}  ")

app = FastAPI(
    title="Langchain + Groq API",
    version="1.0.0",
    description="A simple API that returns jokes about a given topic."
)

add_routes(app, prompt | model, path="/joke")

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)

