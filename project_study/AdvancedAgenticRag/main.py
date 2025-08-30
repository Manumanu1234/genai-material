from fastapi import FastAPI, HTTPException,Request
from typing import Dict
import json
import uvicorn
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.types import Command, interrupt
from langgraph.checkpoint.memory import MemorySaver
from IPython.display import Image, display
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_community.document_loaders import TextLoader, DirectoryLoader
from langchain_community.vectorstores import Chroma
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import FAISS
from langchain_core.tools import tool
from langgraph.graph.message import add_messages
from langchain_core.pydantic_v1 import Field, BaseModel
from langchain.prompts import PromptTemplate
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain.retrievers import EnsembleRetriever, BM25Retriever
from langchain.retrievers import ContextualCompressionRetriever
from langchain.retrievers.document_compressors import DocumentCompressorPipeline, LLMChainFilter
from langchain_community.document_transformers import EmbeddingsRedundantFilter
from langchain.retrievers.document_compressors import FlashrankRerank
from langgraph.prebuilt import ToolNode
from langgraph.graph import MessagesState
from langchain_core.tools import tool

app = FastAPI()

class UserCreate(BaseModel):
    data: str
class FinalGraph(MessagesState):
    question:str
    final_ans:str
class finalOut(BaseModel):
    question: str = Field(description="Modified question should be placed here")

llm = ChatGroq(
    api_key="",
    model_name="gemma2-9b-it",
    temperature=0,
)

llm_structured = llm.with_structured_output(finalOut)

template = (
    "You are an AI assistant. Your job is to modify the question to a more relevant hypothetical one. "
    "Question is: {question}"
)
prompt = PromptTemplate(input_variables=["question"], template=template)
chain = prompt | llm_structured

def query_formater(state):
    last_messages = state["messages"][0].content
    res = chain.invoke({"question": last_messages})
    return {"question": res.question}

def router(state):
    last_message = state['messages'][-1]
    if last_message.tool_calls:
        return "RAG"
    else:
        return "LLM"

def load_and_process_data(file_path):
    try:
        texts = TextLoader(file_path, encoding="utf-8").load()
        chunking = RecursiveCharacterTextSplitter(chunk_size=200, chunk_overlap=30)
        chunks = chunking.split_documents(texts)
        db = FAISS.from_documents(chunks, GoogleGenerativeAIEmbeddings(model="models/embedding-001"))
        return db, chunks
    except UnicodeDecodeError as e:
        print(f"Error decoding file {file_path}: {e}")
        raise
    except Exception as e:
        print(f"Error loading data: {e}")
        raise

db, chunks = load_and_process_data("C:/Users/Manu/Desktop/myproject lastest/project_study/AdvancedAgenticRag/data.txt")

retriver1 = db.as_retriever(search_kwargs={'k': 4})
retriver2 = BM25Retriever.from_documents(chunks, k=4)
final_retriver = EnsembleRetriever(retrievers=[retriver1, retriver2], weights=[0.5, 0.5])

def Rag_Calling():
    _filter = LLMChainFilter.from_llm(llm)
    _redudentfilter = EmbeddingsRedundantFilter(embeddings=GoogleGenerativeAIEmbeddings(model="models/embedding-001"))
    rerank = FlashrankRerank()
    pipeline = DocumentCompressorPipeline(transformers=[_redudentfilter, rerank])
    final_chain = ContextualCompressionRetriever(base_compressor=pipeline, base_retriever=final_retriver)
    return final_chain

@tool
def final_ans1(question):
    "This tool is only used for india related things and india related information"
    template = "You should answer the question based on the context. Context: {context} and Question: {question}"
    prompt = PromptTemplate.from_template(template)
    retriver = Rag_Calling()
    chain = (
        {
            "context": retriver,
            "question": RunnablePassthrough()
        }
        | prompt
        | llm
        | StrOutputParser()
    )
    result = chain.invoke(question)
    return result

tools = [final_ans1]
toolnode = ToolNode(tools)
binded_llm = llm.bind_tools(tools)

def ai_call(state):
    last_messages = state["question"]
    print(last_messages)
    answer = binded_llm.invoke(last_messages)
    print(answer)
    return {"messages": [answer]}

def final_ans2(state):
    result = llm.invoke(state['question'])
    return {"final_ans": result}

workflow = StateGraph(FinalGraph)

def buildgraph():
    workflow.add_node("queryformat", query_formater)
    workflow.add_node("ai_agent", ai_call)
    workflow.add_node("finalansgenerator1", toolnode)
    workflow.add_node("finalansgenerator2", final_ans2)
    workflow.add_edge(START, "queryformat")
    workflow.add_conditional_edges(
        "ai_agent",
        router, {
            "RAG": "finalansgenerator1",
            "LLM": "finalansgenerator2"
        }
    )
    workflow.add_edge("queryformat", "ai_agent")
    workflow.add_edge("finalansgenerator2", END)
    workflow.add_edge("finalansgenerator1", END)
    return workflow.compile()

@app.on_event("startup")
async def startup_event():
    global graph
    print("Initializing graph...")
    graph = buildgraph()
    print("Graph initialized successfully!")

@app.post("/question/")
async def handle_question(request: Request):
    res=await request.json()
    print(res['data'])
    result = graph.invoke({"messages":res['data']})
    response = result['messages'][-1].content
    return {"response": response}


@app.get("/hello")
def ok():
    result = graph.invoke({"messages":"what is Industrial Revival and Economic Optimism for India"})
    response=result['messages'][-1].content
    print(result)
    return {"response": response}
    

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)

