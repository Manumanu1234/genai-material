import requests
import streamlit as st

def get_genai_model(input_text):
  response = requests.post(
    "http://localhost:8000/genai/invoke",
    json={'input': {'topic': input_text}}
   )
  return response.json()['output']['content']


def get_olama_model(input_text):
  response = requests.post(
    "http://localhost:8000/olama/invoke",
    json={'input': {'topic': input_text}}
   )
  return response.json()['output']

st.set_page_config("apis")
st.header("Hey how may help you")
st.title("Welcome")

inp1=st.text_input("enter your text here... genai")
inp2=st.text_input("enter your text here... olama")

if inp1:
    st.write(get_genai_model(inp1))

if inp2:
    st.write(get_olama_model(inp2))