# 1.导包
from langchain_community.llms.tongyi import Tongyi  # 该类与通义千问进行交互
from dotenv import  load_dotenv
import os


#2.加载环境变量
load_dotenv()

#3.实例化通义千问模型
model=Tongyi(model=os.getenv("model_name"),api_key=os.getenv("api_key"),base_url=os.getenv("base_url"))

#4.调用模型
result=model.invoke("帮我写一首关于济南夏天的诗,要求模仿张宗昌风格")

#5.打印模型返回的结果
print(f"result:{result}")

