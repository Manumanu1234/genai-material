from langchain.llms import Cohere
from langchain.chains import LLMChain
from langchain_core.prompts import PromptTemplate, FewShotPromptTemplate
from langchain.embeddings import CohereEmbeddings
from PyPDF2 import PdfReader
from langchain.text_splitter import CharacterTextSplitter
from langchain.vectorstores import FAISS
from langchain.chains.question_answering import load_qa_chain
import numpy as np
llm = Cohere(cohere_api_key="EA5kdJri7hsSOW2i801sXGQSZgW1iP5GwPsB3MF1", temperature=0.8, max_tokens=50)

# Read PDF file
pdf_path = "Java Programming.pdf"
pdf = PdfReader(pdf_path)

raw_text = ''
for page in pdf.pages:
    content = page.extract_text()
    if content:
        raw_text += content

text_splitter = CharacterTextSplitter(
    separator="\n",
    chunk_size=800,
    chunk_overlap=200,
    length_function=len
)
texts = text_splitter.split_text(raw_text)
cohere_api_key = "EA5kdJri7hsSOW2i801sXGQSZgW1iP5GwPsB3MF1"
from sentence_transformers import SentenceTransformer

embedding_model = SentenceTransformer('all-MiniLM-L6-v2')

embeddings = embedding_model.encode(texts).astype(np.float32)

# Create the FAISS index
document_search = FAISS(embeddings=embeddings, documents=texts)

# Load the QA chain with Cohere as the language model
chain = load_qa_chain(Cohere(), chain_type="stuff")

# Query for a specific document
query = "Two Paradigms of Programming"
docs = document_search.similarity_search(query)

# Combine documents into a single string for the QA chain
input_document = "\n".join(docs)  # Modify this as necessary to fit the expected input format

# Run the QA chain
data = chain.run(input_document=input_document, question=query)

# Print the result
print(data)