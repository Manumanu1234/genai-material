from langchain.llms import Ollama
from langchain_google_genai import ChatGoogleGenerativeAI
genai_api="AIzaSyBSirwznYT48ATjBckrPX6bDImkVNlA3GQ"
lanchain_smith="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"
import os
os.environ["LANGCHAIN_TRACING_V2"]="true"
os.environ["LANGCHAIN_API_KEY"]=lanchain_smith
os.environ["LANGCHAIN_PROJECT"]="lanchainplaylist2"
from fastapi import FastAPI
import uvicorn
from langserve import add_routes


app = FastAPI(
    title="LangChain Server",
    version="1.0",
    description="A simple api server using Langchain's Runnable interfaces",
)
add_routes(
    app,
    ChatGoogleGenerativeAI(
    model="gemini-1.5-pro",
    temperature=0,
    max_tokens=None,
    timeout=None,
    max_retries=2,
  ),
  path="/general"
)

model1=ChatGoogleGenerativeAI(
    model="gemini-1.5-pro",
    temperature=0,
    max_tokens=None,
    timeout=None,
    max_retries=2,
)
model2=Ollama(model='codemanu')
from langchain.prompts import ChatPromptTemplate
prompt1 = ChatPromptTemplate([
    ("system", "You are a helpful AI bot.you should give essay for the given topic."),
    ("human", "question:{topic}"),
])
prompt2 = ChatPromptTemplate([
    ("system", "You are a helpful AI bot.you should give 1 sentence answer based on the question"),
    ("human", "question:{topic}"),
])
add_routes(
    app,
    prompt1|model1,
    path="/genai"
)
add_routes(
    app,
    prompt2|model2,
    path="/olama"
)

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)