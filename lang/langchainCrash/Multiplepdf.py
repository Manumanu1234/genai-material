genai_api="AIzaSyBSirwznYT48ATjBckrPX6bDImkVNlA3GQ"
from langchain.prompts import PromptTemplate
from langchain.chains.question_answering import load_qa_chain
from langchain_google_genai import GoogleGenerativeAIEmbeddings
import google.generativeai as genai
import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.vectorstores import FAISS
from langchain.text_splitter import RecursiveCharacterTextSplitter
from PyPDF2 import PdfReader
genai.configure(api_key=genai_api)
import streamlit as st
def pdf_read(pdf):
    text=""
    for i in pdf: 
        pdf_reader=PdfReader(i)
        for page in pdf_reader.pages:
            if page:
             text+=page.extract_text()
        print(text)
        return text
def chunk_splitter(text):
    text_splitter=RecursiveCharacterTextSplitter(chunk_size=10000,chunk_overlap=50)
    chunks=text_splitter.split_text(text)
    return chunks

def vectore_storing(chunks):
    embedding = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
    vector_store = FAISS.from_texts(chunks,embedding=embedding)
    vector_store.save_local("faiss_index")
  
    
from langchain.prompts import ChatPromptTemplate
from langchain.chains import LLMChain
def conversational_chain():
    template = ChatPromptTemplate.from_template(
    "You are a helpful assistant. Given the following context, answer the question.\n\n"
    "Context: {text}\n"
    "Question: {question}\n"
    "Answer:"
    )
    
    prompt_template="""" 
    Answer the question as detailed as possible from the provided contxt make sure to provided context just say "answer is not availble not provide any answer"
    Context:\n{context}\n
    Question:\n{question}\n
    """
    prompt=PromptTemplate(
        input_variables=['context','question'],
        template=prompt_template
    )
    model=ChatGoogleGenerativeAI(model="gemini-pro",temperature=0.3)
    chain=load_qa_chain(model,chain_type="stuff",prompt=prompt)
    #chain = LLMChain(llm=model, prompt=template)
    return chain

def user_input(question):
    embedding = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
    new_db = FAISS.load_local("faiss_index", embedding,allow_dangerous_deserialization=True)
    print("FAISS index loaded successfully.")
    docs = new_db.similarity_search(question)
    chain = conversational_chain()
    response=chain.run({'input_documents':docs,'question':question})
    st.write(response)
    
    
def main():
    st.set_page_config("Chat with Multiple pdf")
    st.header("Chat with your pdf using gemini")
    
    user_question=st.text_input("enter the question....")
    
    if user_question:
        user_input(user_question)
    
    with st.sidebar:
        st.title("Menue: ")
        pdf_docs = st.file_uploader("Upload your PDFs", type=["pdf"], accept_multiple_files=True)

        if st.button("submit"):
            with st.spinner("processing..."):
                raw_text=pdf_read(pdf_docs)
                text_chunks=chunk_splitter(raw_text)
                vectore_storing(text_chunks)
                st.success("done")

if __name__ == "__main__":
    main()
