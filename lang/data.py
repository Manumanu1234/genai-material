import streamlit as st
import os
from langchain.llms import Cohere
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from constant import open_ai
os.environ["OPENAI_API_KEY"] = open_ai
cohere_api_key = "EA5kdJri7hsSOW2i801sXGQSZgW1iP5GwPsB3MF1"
llm = Cohere(cohere_api_key=cohere_api_key, temperature=0.8)
input_text = "prime minister"
datas = llm(input_text)
print(datas)
