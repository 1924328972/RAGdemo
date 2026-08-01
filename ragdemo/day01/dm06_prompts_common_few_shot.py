"""
案例:
    演示如何制作  通用的 提示词模板 ->少样本
"""

from langchain_core.prompts import PromptTemplate,FewShotPromptTemplate  # 用于创建提示词模板(固定指令+动作参数+实现指令复用)
from langchain_community.llms.tongyi import Tongyi  # 调用通义千问模型
from dotenv import load_dotenv
import os

#1.加载环境变量
load_dotenv()

#2.实例化通义模型
llm=Tongyi(model=os.getenv("model_name"),api_key=os.getenv("api_key"))

#3.定义示例(few-shot核心 ,给模型提供参考样例)
examples = [
    {"word": "开心", "antonym": "难过"},
    {"word": "高", "antonym": "矮"},
]

#4.定义示例的提示词模板
examples_template="""
单词:{word}
反义词:{antonym}
"""

#5.构建提示词模板对象
examples_prompt = PromptTemplate(
    input_variables=["word", "antonym"],
    template=examples_template
)

# print(examples_prompt)

#6.构建few_shot 提示词模版对象(保护:示例,前缀,后缀,形成完整提示)
few_shot_prompt=FewShotPromptTemplate(
    examples=examples,   #准备传入好的实例列表
    example_prompt=examples_prompt , #传入单个示例目标(即:定义示例格式)
    example_separator="" ,        #示例之间的分隔符(这里为空,)
    prefix="请给出每个单词的反义词",  #提示的前缀(说明任务:生成反义词)
    suffix="\n单词:{input}\n反义词:", #提示的后缀,
    input_variables=['input'],   #声明最终需要用户输入的变量
)

str=input("请输入词,给你返回反义词")
#7.生成具体的提示词
prompt=few_shot_prompt.format(input=str)

#8.输出提示词
# print(prompt)

#9.调用大模型 打印结果
result=llm.invoke(prompt)
print(f"result:{result}")

