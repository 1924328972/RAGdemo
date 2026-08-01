"""
用于演示字符串解析器，从模型返回的原始格式(元数据  源数据)中，直接获取字符串结果
"""
from langchain_community.llms.tongyi import Tongyi
from langchain_core.prompts import PromptTemplate,ChatPromptTemplate #创建通用的提示词模板
from langchain_core.output_parsers import  StrOutputParser #将模型的输出解析为:字符串
from dotenv import load_dotenv
import os
load_dotenv()
#1.实例化通义千问
model=Tongyi(model=os.getenv("model_name"),api_key=os.getenv("api_key"))
#2.创建提示词模板
prompt=ChatPromptTemplate.from_template("解释{topic}是什么,回答控制在20字以内")
#4.创建字符串解析器
parser=StrOutputParser()
#5.组合处理链条
chain=prompt|model|parser
#6.调用模型
result=chain.invoke({"topic":"AI"})
print(f"result:{result}")