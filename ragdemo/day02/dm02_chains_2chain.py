"""
演示如何使用langchain的链式结构实现多步翻译(中文->英文->法文)
"""
from langchain.chains.llm import LLMChain #构建基于大语言模型的处理链条(串联提示词模板和模型)
from langchain_community.llms.tongyi import Tongyi
from langchain_core.prompts import PromptTemplate  #创建通用的提示词模板
from dotenv import load_dotenv
import os
from langchain.chains.sequential import SimpleSequentialChain  #用于将多个单链条按照顺序进行串联(实现多步流程)


load_dotenv()
#2.实例化通义千问
model=Tongyi(model=os.getenv("model_name"),api_key=os.getenv("api_key"))
#3.提示词模板
translate_template="你是一个专业的翻译家，请将输入的中文翻译成英文，下面是要翻译的句子:{sentence},只输出翻译后的英文"
#将上述模板定义为提示词模板对象
prompt_template1=PromptTemplate(input_variables=["sentence"],template=translate_template)

#4.定义第二个提示词模板
translate_template_2="你是一个专业的翻译家，请将输入的英文翻译成西班牙语，下面是要翻译的句子:{english},只输出翻译后的西班牙语"
prompt_template2=PromptTemplate(input_variables=["english"],template=translate_template_2)
#5.组装处理链条结构 即：第一个模型的输出作为第二个模型的输入
#写法1
#（单）链1
first_chain=LLMChain(llm=model,prompt=prompt_template1)
#（单）链2
second_chain=LLMChain(llm=model,prompt=prompt_template2)
#6.将两个单链条按照顺序进行串联 参1：指定链条的顺序 参2：指定是否打印中间结果
chain=SimpleSequentialChain(chains=[first_chain,second_chain],verbose=True)

#写法3
chain=prompt_template1|model|prompt_template2|model

#写法2：使用新链式语法组装多步的链条
#（单）链1
# first_chain=prompt_template1|model  #第一个链条:中文->英文
# #（单）链2
# second_chain=prompt_template2|model
# chain=first_chain|second_chain
result=chain.invoke({"input":"我是一名程序员"})
print(f"result:{result}")