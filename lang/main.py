import streamlit as st
import os
from langchain.llms import Cohere
from langchain.chains import LLMChain
from langchain_core.prompts import PromptTemplate
from langchain.chains import SequentialChain
from constant import open_ai

os.environ["OPENAI_API_KEY"] = open_ai


st.set_page_config(page_title="Person Details", page_icon="🧠", layout="centered")
st.title("🔗 Person Details ")

st.markdown("""
    Welcome to the **Person Details App**! 🌟  
    Enter a name below, and explore how this app generates insightful information across various aspects.
""")
input_text = st.text_input("🔍 Search for information about a person", placeholder="Type a name...")
llm = Cohere(cohere_api_key="EA5kdJri7hsSOW2i801sXGQSZgW1iP5GwPsB3MF1", temperature=0.8)
first_input_prompt = PromptTemplate(
    input_variables=['name'],
    template="Tell me about {name}"
)
chain1 = LLMChain(llm=llm, prompt=first_input_prompt, verbose=True, output_key='person')

second_input_prompt = PromptTemplate(
    input_variables=['person'],
    template="How old is {person}?"
)
chain2 = LLMChain(llm=llm, prompt=second_input_prompt, verbose=True, output_key='dob')

third_input_prompt = PromptTemplate(
    input_variables=['dob'],
    template="What is the name of {dob} wife?"
)
chain3 = LLMChain(llm=llm, prompt=third_input_prompt, verbose=True, output_key='wife_name')

forth_input_prompt = PromptTemplate(
    input_variables=['person'],
    template="What are {person}'s hobbies?"
)
chain4 = LLMChain(llm=llm, prompt=forth_input_prompt, verbose=True, output_key='hobies')
parent_chain = SequentialChain(
    chains=[chain1, chain2, chain3, chain4],
    verbose=True,
    input_variables=['name'],
    output_variables=['person', 'dob', 'wife_name', 'hobies']
)
if input_text:
    with st.spinner("Fetching information..."):
        result = parent_chain({'name': input_text})
        st.subheader("🔎 Results")
        st.write(f"**Person**: {result['person']}")
        st.write(f"**Age**: {result['dob']}")
        st.write(f"**Wife's Name**: {result['wife_name']}")
        st.write(f"**Hobbies**: {result['hobies']}")
    st.success("✅ Done!")
