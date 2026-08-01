"""
    演示文档加载器
    pip install langchain-unstructured==0.1.6
"""

# 演示 Unstructuredloader 加载文件      注意!!!这个代码执行的可能有些慢,需要等一下   [Document，Document,Document,Document....]
from langchain_unstructured import UnstructuredLoader

# 1.创建对象  参1: 要加载的文件路径  参2:文件编码
loader = UnstructuredLoader("../data/衣服属性.txt", encoding="utf-8")

# 2.调用load方法,加载数据到内存中
# docs=loader.lazy_load()
docs=loader.load()

# for doc in docs:
#     print(doc)

# 3.打印加载的相关信息
print(docs)

#4.获取列表的长度
# print(len(docs))
#
# #5.
# print(f"第1行的内容{docs[0].page_content}")
#

#演示textLoader  加载文件
# from langchain_community.document_loaders import TextLoader
#
# #1.创建TextLoaderd对象
# loader=TextLoader("../data/衣服属性.txt",encoding="utf-8")
#
# #2.调用loader方法 加载数据到内存中
# docs=loader.load()
#
# #3.打印加载结果
# print(f"docs:{docs}")
# print(f"docs:{len(docs)}")  #长度是1 整个就是一个document对象
# print(f"{docs[0].page_content.split('\n')}")
#
# print('第1行的内容:{}'.format(docs[0].page_content.split('\n')[0]))

