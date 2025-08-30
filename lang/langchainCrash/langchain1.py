from langchain.llms import Cohere
from langchain.prompts import PromptTemplate
open_ai="ypNcrBlfBFGtrTGM74vdKRWUawaog9nJR4Ay5J4T"

llm=Cohere(cohere_api_key=open_ai,temperature=0.6,max_tokens=50)
#data=llm.predict("hello")
import os
from langchain import HuggingFaceHub
os.environ["HUGGINGFACEHUB_API_TOKEN"] = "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"


#llm_hugging = HuggingFaceHub(repo_id="google/flan-t5-large", model_kwargs={"temperature": 0, "max_length": 100})

#data = llm_hugging.predict("Who is the prime minister of India?")
#print(data)

"""propmp_template=PromptTemplate(
    input_variables=['country'],
    template="which is the more  famous food {country}",
)
propmp_template1=PromptTemplate(
    input_variables=['food'],
    template="which is most {food}  state in india",
)
from langchain.chains import LLMChain
chain1=LLMChain(llm=llm,prompt=propmp_template,output_key='food')
chain2=LLMChain(llm=llm,prompt=propmp_template1,output_key='states')

from langchain.chains.sequential import SequentialChain
chains_connect=SequentialChain(
    chains=[chain1,chain2],
    input_variables=['country'],
    output_variables=['food','states']
)
print(chains_connect.invoke({'country':'india'}))

print("chat cohere")

"""

from langchain_cohere import ChatCohere
from langchain.prompts.chat import ChatPromptTemplate
from langchain.schema import BaseOutputParser
from langchain.schema import AIMessage,SystemMessage,HumanMessage
chatllm = ChatCohere(cohere_api_key=open_ai, model="command-r")

#print(chatllm([SystemMessage(content="You are movie director"),HumanMessage('who is the famouse indian director')]).content)

class comaseprate(BaseOutputParser):
    def parse(self,text:str):
        return text.strip().split(",")

template="you should give 5 coma seperated value"
human_template="{text}"
chatprompt=ChatPromptTemplate.from_messages([
    ("system",template),
    ("human",human_template)]
)
chain3=chatprompt|chatllm|comaseprate()
print(chain3.invoke({"text":"intelligent"}))