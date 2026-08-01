"""
演示langchain CharacterTextSplitter
分割文本，分割已有document对象
分割逻辑：
    找分割符(默认\n\n)来拆分文本，同时保证拆出来的每段不会太长
"""
from langchain.text_splitter import CharacterTextSplitter #按照指定字符分割文本的工具(核心功能:将长文本拆分成指定的文本块)
from langchain_core.documents import Document #langchain的文档(封装文本内容和元数据)

#1.创建字符文本分割器
text_splitter=CharacterTextSplitter(
    separator=' ' , #指定分割符为空
    chunk_size=5, # 指定每个分割块的最大的字符数(包含空格)
    chunk_overlap=0 #指定相邻块之间的重叠的字符数(此处设置为1，避免分割导致语义断裂)
)

#2.对单句的文本进行分割  split_text()
result1=text_splitter.split_text("1234567 890ABCDEF")
print(f"result:{result1}")
#3.对多句话文本创建文档进行分割->create_documents()函数
result2=text_splitter.create_documents(['a b c d e f','e f g h'])
print(result2)