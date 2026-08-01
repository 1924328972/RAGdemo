from langchain_community.llms.tongyi import Tongyi
from langchain_core.prompts import PromptTemplate,ChatPromptTemplate #创建通用的提示词模板
from langchain_core.output_parsers import  StrOutputParser,CommaSeparatedListOutputParser #将模型的输出解析为:字符串
from dotenv import load_dotenv
import os
load_dotenv()
#1.实例化通义千问
model=Tongyi(model=os.getenv("model_name"),api_key=os.getenv("api_key"))

#创建列表解析器
parser=CommaSeparatedListOutputParser()
#获取解析器要求的输出结果
format_instructions=parser.get_format_instructions()
# print(f"format_instructions:{format_instructions}")
#4.定义聊天提示词模板
prompt=ChatPromptTemplate.from_template("列出{topic}的五个重要特点\n{format_instructions}生成结果为中文")

#5.组合组件
chain=prompt|model|parser
result=chain.invoke({"topic":"把脉","format_instructions":format_instructions})
print(result)