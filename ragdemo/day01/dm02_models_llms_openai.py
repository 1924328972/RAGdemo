"""
案例
    演示如果通过langchain的LLMs方式->chatOpenAI 来调用阿里模型
    之前代码只能使用tongyi.现在使用open ai 公共的方式调用大模型
"""
from langchain_openai import ChatOpenAI  # 遵循openai的格式进行模型交互
import os
from dotenv import load_dotenv

# 1.加载环境变量
load_dotenv()

# 2.实例化模型
model = ChatOpenAI(
    model=os.getenv("model_name"),
    temperature=0.99,
    max_tokens=1024,
    base_url=os.getenv("base_url"),
    api_key=os.getenv("api_key")
)

# 3.
result = model.invoke("给我讲一个笑话")

# 4.
print(result.content)
