from langchain.llms import CTransformers
from langchain.prompts import PromptTemplate


noofwords="300"
blog_style="DataScinteist"
input_text="large language model"
hugginfacetoken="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"


template="write a {blog_style} job profile for a topic {input_text} within {noofwords} words"
prompt=PromptTemplate(input_variables=['input_text','blog_style','noofwords'],
                      template=template)

llm=CTransformers(model="llama-2-7b-chat.ggmlv3.q8_0.bin",
                  model_type='llama',
                  config={'max_new_tokens':256,'temperature':0.01})

print(llm(prompt.format(input_text=input_text,blog_style=blog_style,noofwords=noofwords)))
