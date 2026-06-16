from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import streamlit as st 
import os
from dotenv import load_dotenv

load_dotenv(override=True)

prompt=ChatPromptTemplate.from_messages(
  [
    ("system","You are a helpful assistant."),
    ("user","{question}")
  ]   
)

#streamlit framework
st.title("Chatbot Langchain")
input_text=st.text_input("Ask a question")
output_parser=StrOutputParser()
llm=ChatGroq(model="openai/gpt-oss-120b")

if input_text:
    response=llm.invoke(prompt.format(question=input_text))
    st.write(response.content)