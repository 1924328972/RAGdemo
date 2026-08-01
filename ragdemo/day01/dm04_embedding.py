# 导包
import os
from langchain_community.embeddings import DashScopeEmbeddings  # 调用该类提供嵌入模型(把文本->向量)
from dotenv import load_dotenv

# 1.
load_dotenv()

# 2.加入嵌入模型(初始化 嵌入模型对象)
embedding = DashScopeEmbeddings(dashscope_api_key=os.getenv("api_key")
                                , model="text-embedding-v4")

# 3.单个文档嵌入(处理单个文本)
result = embedding.embed_query("你好")
print(f"result：{result}")  # 1536  1024

print("*" * 40)

# 4.多个文档(处理文本转向量)
result2 = embedding.embed_documents(['你好'])  # documents方式
print(f"result2：{result2}")  # 1536  1024

# V1 : 因为底层实现方式不一样, 所以出来的词向量不一样. 一种query方式 一种document方式
# V4 : 一样!
