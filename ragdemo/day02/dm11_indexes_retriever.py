from langchain.text_splitter import  CharacterTextSplitter  #按字符规则分割文档
from langchain_chroma import Chroma                          #操作chroma向量数据库
from langchain_community.document_loaders import TextLoader  #加载文本文件
from langchain_community.embeddings import DashScopeEmbeddings  #文本转向量
from dotenv import  load_dotenv                                  #读取.env
import os

#1.读取环境变量
load_dotenv()

#2.加载文档
loader=TextLoader("../data/pku.txt",encoding="utf-8")

#2.2调用load方法加载文档
docs=loader.load()

#3.1文档分块
text_splitter= CharacterTextSplitter(separator="\n\n",chunk_size=200,chunk_overlap=30)
#3.2调用split_documents方法块
split_docs=text_splitter.split_documents(docs)
#3.3打印分块后的文档
# print(f"split_docs:{split_docs}")

#4.文档向量存储(把分块文档存储chroma向量数据库)
#4.1加载嵌入模型
embedding=DashScopeEmbeddings()
#4.2首次创建向量数据库(初始化存储).只做一次,产生文件后,就不用做了
#参1:待存储的分块文档  参2:用于生成向量的嵌入模型   参3: 向量数据存储本地目录(路径)
# chromaDB=Chroma.from_documents(documents=split_docs,embedding=embedding,persist_directory="./chroma_db")

#4.3加载已经存在的向量数据库(适用于:已经创建数据库场景)
chromaDB=Chroma(persist_directory="./chroma_db",embedding_function=embedding)
#5.相似性查询
#5.1定义查询语句:即要检索的问题
query="1937年北京大学发生了什么?"
#5.2   similarity_search() 方法进行相似性查询
#参1: 查询文本  参2:返回最相似的前K个文档(默认4个)
result=chromaDB.similarity_search(query,k=2)

# print(f"result：{result}")

#查看第1篇文档

print(f"result：{result[0].page_content}")