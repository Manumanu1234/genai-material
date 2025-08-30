
import cohere
import langchain 
from langchain.document_loaders import PyPDFDirectoryLoader
from langchain.document_loaders import PyPDFLoader
from langchain.vectorstores import Pinecone
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings.cohere import CohereEmbeddings
from langchain_pinecone import PineconeVectorStore
from pinecone.grpc import PineconeGRPC as Pinecone
from pinecone import ServerlessSpec, PodSpec  
def read_document(doc):
    document=PyPDFLoader(doc)
    file=document.load()
    return file

pdf_path = "Java Programming.pdf"
file_page=read_document(pdf_path)

def chuck_splitter(docs,chunk_size=800,chunk_overlap=50):
    text_splitter=RecursiveCharacterTextSplitter(chunk_size=chunk_size,chunk_overlap=chunk_overlap)
    datas=text_splitter.split_documents(docs)
    for i, chunk in enumerate(datas):
        chunk.metadata = {"id": f"chunk_{i}", "original_text": chunk.page_content}  # Add original text if needed
    
    return datas

afterchunk=chuck_splitter(docs=file_page)

embedding=CohereEmbeddings(cohere_api_key="EA5kdJri7hsSOW2i801sXGQSZgW1iP5GwPsB3MF1",user_agent="manu")
vector=embedding.embed_query("how are you manu")



import pinecone
pinecone_apikey="d8548be4-c128-45cc-af8d-8951ea355798"
pinecone_indexid="lanchainvector"



pc = Pinecone(
    api_key=pinecone_apikey,
)


index = pc.Index('lanchainvector')

for chunk in afterchunk:
   vector = embedding.embed_query(chunk.page_content)  
   index.upsert(vectors=[(chunk.metadata['id'], vector)], namespace="manu")
    
def retrive_qury(qure,k=2):
    query_vector = embedding.embed_query(qure)
    matching_result = index.query(queries=[query_vector], top_k=k)
    return matching_result['matches']

from langchain.llms import Cohere

cohere_api_key = "EA5kdJri7hsSOW2i801sXGQSZgW1iP5GwPsB3MF1"
llm = Cohere(cohere_api_key=cohere_api_key, temperature=0.8)
from langchain.chains.question_answering import load_qa_chain

chain=load_qa_chain(llm,chain_type="stuff")
def retirve_anwer(query):
    doc_search=retrive_qury(query)
    print(doc_search)
    response=chain.run(input_documents=doc_search,question=query)
    return response

our_qury="oop concept"
answer=retirve_anwer(our_qury)
print(answer)


    