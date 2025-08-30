from PyPDF2 import PdfReader
from langchain.prompts import PromptTemplate
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains.summarize import load_summarize_chain
from langchain.docstore.document import Document 
from langchain.llms import Cohere  


llm = Cohere(cohere_api_key="EA5kdJri7hsSOW2i801sXGQSZgW1iP5GwPsB3MF1", temperature=0.7)


pdf = PdfReader("sample.pdf")
raw_text = ''
for i,page in enumerate(pdf.pages):
    text = page.extract_text()
    if text:
        raw_text += text


text_splitter = RecursiveCharacterTextSplitter(chunk_size=700, chunk_overlap=50)
chunks = text_splitter.create_documents([raw_text])  # These are Document objects

map_prompt_template = "Please summarize this text: {text}"

final_prompt_template = ("Provide a final summary of the entire document with important points. "
                         "Add a generic title. Start the summary with an introduction and provide the "
                         "summary in numbered points for a speech. Speech: {text}")

# Create prompt templates
map_prompt = PromptTemplate(
    input_variables=['text'],
    template=map_prompt_template
)
final_prompt = PromptTemplate(
    input_variables=['text'],
    template=final_prompt_template
)

chain1 = load_summarize_chain(
    llm,
    chain_type="refine",
    question_prompt=map_prompt,
    refine_prompt=final_prompt,
    verbose=False  
)

summary = chain1.run(chunks)  
print(summary)
       