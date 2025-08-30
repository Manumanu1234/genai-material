"""{
  "clientId": "nLvWhoBRSFfPXNaoemFipvSS",
  "secret": "w+f6QfdBf91Hg9H_yJBvtyWARUSZqU+oS+XF.XrnZP4KLDElFEZSu6U2KXOY.r3eDavZu.qcpUK0HSZei,DnmAXsDNHS9eMgm4oY3_s+5wy6K498lhFx9oDR35Zd82Xh",
  "token": "AstraCS:nLvWhoBRSFfPXNaoemFipvSS:0552f7772ff54fc32bc1f5d1f427a0b4dc114f16c6be7be7c1da4c116ab98894"
}"""

ASTRA_DB_ID="a3184f29-df63-47ae-8586-eae31510ce8b"
ASTRA_DB_TOKEN="AstraCS:nLvWhoBRSFfPXNaoemFipvSS:0552f7772ff54fc32bc1f5d1f427a0b4dc114f16c6be7be7c1da4c116ab98894"
open_ai="ypNcrBlfBFGtrTGM74vdKRWUawaog9nJR4Ay5J4T"

from langchain.llms import Cohere
from langchain.embeddings import CohereEmbeddings
from langchain.vectorstores import Pinecone

from langchain.document_loaders import PyPDFDirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter


pdf=PyPDFDirectoryLoader("documents/")
document=pdf.load()
#print(document)

text=RecursiveCharacterTextSplitter(chunk_size=800,chunk_overlap=20)
text_splitter=text.split_documents(document)

embedding=CohereEmbeddings(cohere_api_key="ypNcrBlfBFGtrTGM74vdKRWUawaog9nJR4Ay5J4T",user_agent="manu")
data=embedding.embed_query("how are you")
print(len(data))
api_key="d8548be4-c128-45cc-af8d-8951ea355798"
pc = Pinecone(
    api_key=api_key,
)
index = pc.Index('lanchainvector')

for chunk in text_splitter:
   vector = embedding.embed_query(chunk.page_content)  
   index.upsert(vectors=[(chunk.metadata['id'], vector)], namespace="manu")

