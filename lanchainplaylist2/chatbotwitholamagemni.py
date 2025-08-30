genai_api="AIzaSyBSirwznYT48ATjBckrPX6bDImkVNlA3GQ"
lanchain_smith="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"
import google.generativeai as genai
from langchain.prompts import ChatPromptTemplate
from langchain.llms import Ollama
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
import streamlit as st
import os 
from dotenv import load_dotenv
LANGCHAIN_TRACING_V2=True
LANGCHAIN_ENDPOINT="https://api.smith.langchain.com"
LANGCHAIN_API_KEY=lanchain_smith
LANGCHAIN_PROJECT="lanchainplaylist2"

os.environ["LANGCHAIN_TRACING_V2"]="true"
os.environ["LANGCHAIN_API_KEY"]=lanchain_smith
os.environ["LANGCHAIN_PROJECT"]="lanchainplaylist2"
prompt = ChatPromptTemplate([
    ("system", "You are a helpful AI bot.you should give answer based on the question. Your name is Manu."),
    ("human", "question:{user_input}"),
])
llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-pro",
    temperature=0,
    max_tokens=None,
    timeout=None,
    max_retries=2,
)
llm2=Ollama(model='codemanu')

output_parser=StrOutputParser()
chain=prompt|llm2|output_parser
st.set_page_config("welcome to question answer chat bot")
input=st.text_input("type your question")

if input :
    data=chain.invoke({"user_input": input})
    print(data)
    st.write(data)