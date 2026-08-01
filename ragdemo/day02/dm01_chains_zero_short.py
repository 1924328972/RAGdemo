"""
演示如何使用langchain攻坚中文到英文翻译任务流程->展示LLMchain以及管道语法的使用

"""

from langchain.chains.llm import LLMChain #构建基于大语言模型的处理链条(串联提示词模板和模型)
from langchain_community.llms.tongyi import Tongyi
from langchain_core.prompts import PromptTemplate  #创建通用的提示词模板
from dotenv import load_dotenv
import os
load_dotenv()

#2.加载环境变量
model=Tongyi(model=os.getenv("model_name"),api_key=os.getenv("api_key"))
#3.创建提示词模板
translate_template="你是古汉语翻译专家,请将输入的中文件翻译成文言文，下面是要翻译的句子:{sentence},只输出翻译后的文言文"
#4.使用提示词模板创建提示词对象
prompt_template=PromptTemplate(input_variables=["sentence"],
                      template=translate_template)
#5.组装处理的链条
#1传统方式 参1：模型 参2：提示词模板
# chain=LLMChain(llm=model,prompt=prompt_template)

#2.
chain=prompt_template|model


#6.调用大模型
result=chain.invoke({"sentence":"有志同道合的朋友从远方来，不也愉快吗?"})
print(f"result:{result}")