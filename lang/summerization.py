from langchain_cohere import ChatCohere
from langchain import PromptTemplate
from langchain.chains import LLMChain
from langchain.llms import Cohere
from langchain.schema import AIMessage,SystemMessage,HumanMessage


speach="""In the body, the fewer the main points the better. For short classroom speeches, under 10 minutes, speeches should not have more than three main points. For longer speeches, more than five main points ensures that audiences will have trouble following and remembering the speech. In the speech, main points should be clearly stated and "signposted," marked off as distinct and important to the audience. Transitions often serve to signpost new points, as do pauses before an important idea. Additionally, speakers might number main points—first, second, third or first, next, finally. Always make it easy for the audience to recognize and follow key ideas.

There are several common modes of organizing the information in the body of your speech:

Temporal organization groups information according to when it happened or will happen. Types of temporal patterns include chronological (in the sequence it occurred) and reverse chronological (from ending back to start). Inquiry order is one special mode of temporal organization useful in presenting some kinds of research: here you organize the body in accord with the unfolding processes of thinking and gathering data, taking the audience from the initial curiosity and questions to final results.

Cause-effect is a related mode of organization, showing how one event brings about another. Cause-effect, like other temporal modes, may be used for past, present, or future events and processes. Cause-effect can also be reversed, from effect back to cause.

Spatial patterns group and organize your speech based on physical arrangement of its parts. If a speech is describing a place, a physical object, or a process of movement--downtown Mercer, a plant cell, or the Battle of Shiloh--spatial patterns can be useful.

Topical designs are appropriate when the subject matter has clear categories of division. Government in the United States, for instance, falls into federal, state, and local categories; or into executive, legislative, and judicial branches; into elected and appointed officials. Categories like these can help divide the subject matter to organize the main points.

Compare/contrast takes two or more entities and draws attention to their differences and/or similarities. Sometimes speakers explain a difficult subject by comparing it with an easier, more accessible one--to explain nuclear fusion with the stages of high school romance, for instance. The use of analogies often assists in audience understanding. """

chat_messsage=[
    SystemMessage(content="you are a intelligent ai text summerization assistent"),
    HumanMessage(content=f'Please provide a short and consise Summerize of the \n Text : {speach}')
]
from constant import open_ai




#print(llm(chat_messsage).content)

coustomtemp='summerize the text {speach} into the {language}'

prompt=PromptTemplate(
    input_variable=['speach','language'],
    template=coustomtemp
)
#chain=LLMChain(llm=llm,prompt=prompt)
#data=chain.run({'speach':speach,'language':'Malayalam'})
#print(data)


from PyPDF2 import PdfReader
llm=Cohere(cohere_api_key=open_ai,temperature=0.7)
pdf=PdfReader("Java Programming.pdf")

raw_text=''
for page in pdf.pages:
    text=page.extract_text()
    if text:
        raw_text+=text


from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.docstore.document import Document
from langchain.chains.summarize import load_summarize_chain

text_splitter = RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=50)
chunks=text_splitter.create_documents([raw_text])
#print(chunks)

map_prompt_template = "Please summarize this text: {text}"
final_prompt_template = ("Provide a final summary of the entire document with important points. "
                         "Add a generic title. Start the summary with an introduction and provide the "
                         "summary in numbered points for a speech. Speech: {text}")

map_prompt = PromptTemplate(
    input_variables=['text'],
    template=map_prompt_template
)
final_prompt = PromptTemplate(
    input_variables=['text'],
    template=final_prompt_template
)

chain1=load_summarize_chain(
    llm,
    chain_type="map_reduce",
    map_prompt=map_prompt,
    combine_prompt=final_prompt,
    verbose=False
)
print(chunks)
summery=chain1.run(chunks)
print(summery)

