from langchain_cohere import ChatCohere
from langchain.schema import HumanMessage, SystemMessage, AIMessage
import streamlit as st

cohere_api_key = "EA5kdJri7hsSOW2i801sXGQSZgW1iP5GwPsB3MF1"
chat = ChatCohere(cohere_api_key=cohere_api_key, temperature=0.8,max_tokens=5)
st.set_page_config(page_title="Conversational Q&A Chatbot")
st.header("Hey, Let's Chat")

if 'flow' not in st.session_state:
    st.session_state['flow'] = [
        SystemMessage(content="You are movie director")
    ]

def get_openai_response(question):
    st.session_state['flow'].append(HumanMessage(content=question))
    response = chat(st.session_state['flow'])
    ai_response = response.content
    st.session_state['flow'].append(AIMessage(content=ai_response))
    return ai_response
    
user_input = st.text_input("Input: ", key="input")
submit = st.button("Ask question")
if submit:
    response = get_openai_response(user_input)
    st.subheader("The Response is")
    st.write(response)
 
