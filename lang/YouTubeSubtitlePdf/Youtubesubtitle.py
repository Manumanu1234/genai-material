from youtube_transcript_api import YouTubeTranscriptApi
from langchain.llms import Cohere
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains.summarize import load_summarize_chain
from langchain.prompts import PromptTemplate
video_id="wnXZpHGTks8"
open_ai="ypNcrBlfBFGtrTGM74vdKRWUawaog9nJR4Ay5J4T"
str=YouTubeTranscriptApi.get_transcript(video_id)

raw_text=""
for i in str:
    raw_text=raw_text+i["text"]



text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=10000,
    chunk_overlap=20,
)
splitted_text=text_splitter.create_documents([raw_text])

map_prompt_template = "Please give the important points of this : {text}"

final_prompt_template = ("Provide a final important point wise html structure with heading and sub heading  amazing font of this text: {text}")

prompt1=PromptTemplate(
    input_variables=['text'],
    template=map_prompt_template
)
prompt2=PromptTemplate(
    input_variables=['text'],
    template=map_prompt_template
)

final_prompt_temp="write about  the text:{text}"
temp1=PromptTemplate(
    input_variables=['text'],
    template=final_prompt_temp
)
print(temp1.format(text="india"))

from langchain.llms import CTransformers


#llm=CTransformers(model="llama-2-7b-chat.ggmlv3.q8_0.bin",model_type='llama',config={'max_new_tokens':256,'temperature':0.01})
#data=llm.predict(temp1.format(text="india"))
#print(data)




#llm=Cohere(cohere_api_key=open_ai,temperature=0.6)
from langchain import HuggingFaceHub
"""llm2 = HuggingFaceHub(
    repo_id="sshleifer/distilbart-cnn-12-6", 
    huggingfacehub_api_token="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",
    model_kwargs={"temperature": 0.6}
)"""


genai_api="AIzaSyBSirwznYT48ATjBckrPX6bDImkVNlA3GQ"
import google.generativeai as genai


genai.configure(api_key=genai_api)
llm3 = genai.GenerativeModel("gemini-1.5-flash")
chain=load_summarize_chain(
    llm=llm3,
    chain_type="map_reduce",
    map_prompt=prompt1,
    combine_prompt=prompt2
)
output = chain.run(splitted_text)
print(output)


