"""
案例:
    演示如何制作通用的提示词模板 ->零样本学习
"""
from langchain_core.prompts import PromptTemplate  # 用于创建提示词模板(固定指令+动作参数+实现指令复用)
from langchain_community.llms.tongyi import Tongyi  # 调用通义千问模型
from dotenv import load_dotenv
import os

# 1.加载环境变量
load_dotenv()

# 2.实例化通义千问模型
llm = Tongyi(model=os.getenv("model_name"), api_key=os.getenv("api_key"))

# 3.定义提示词模板 (占位符的思想)
translate_template = "你是一个姻缘和风水大师,请输入你要算的人生辰八字:{bazi},开始计算"

#4.创建PromptTemplate对象 ,将模板字符串和动态变量关联
#参1:指定使用的模板
#参2:声明模版中需要替换的变量名称
prompt_template = PromptTemplate(template=translate_template, input_variables=["bazi"])

#5.第1次调用模型提示词
prompt=prompt_template.format(bazi="1984 年 5 月 29 日  男 和 1986 年 8 月 8 日 女 算,姻缘")

#6.打印生成完的提示词
print(prompt)

#7.调用大模型
result=llm.invoke(prompt)

print(f"result:{result}")

