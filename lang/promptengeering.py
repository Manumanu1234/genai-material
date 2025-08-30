from langchain.llms import Cohere
from langchain.chains import LLMChain
from langchain_core.prompts import PromptTemplate,FewShotPromptTemplate

demo_template="act as a financial adviser and tell about {fin}"

prompt=PromptTemplate(
    input_variables=['fin'],
    template=demo_template
)
data1=prompt.format(fin='incometax')
print(data1)
llm = Cohere(cohere_api_key="EA5kdJri7hsSOW2i801sXGQSZgW1iP5GwPsB3MF1", temperature=0.8,max_tokens=50)
chain1=LLMChain(llm=llm,prompt=prompt)
data2=chain1.run('gdp')
print(data2)

demo_template2="translate {sentence} into {language}"
prompt2=PromptTemplate(
    input_variables=['sentence','language'],
    template=demo_template2
)
chain2=LLMChain(llm=llm,prompt=prompt2)
data3=chain2.run({'sentence':'how are you','language':'Malayalam'})
print(data3)

demo_template3="words:{word} antonym:{antonamy}"

promt3 = PromptTemplate(
    input_variables=["word", "antonym"],
    template="The antonym of {word} is {antonym}."
)

example = [{'word':'happy', 'antonym':'sad'}, {'word':'tall', 'antonym':'short'}]

few_short_prompt = FewShotPromptTemplate(
    examples=example,
    example_prompt=promt3,
    prefix='Give the antonym of every input\n',
    suffix='words: {input}',
    input_variables=['input'],
    example_separator='\n'
)
print(few_short_prompt.format(input='big'))

chain3=LLMChain(llm=llm,prompt=few_short_prompt)
data4=chain3.run({'input':'manu'})
print(data4)