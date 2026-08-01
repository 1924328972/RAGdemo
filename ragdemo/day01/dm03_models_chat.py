import os
from langchain_community.chat_models.tongyi import ChatTongyi #用于和通义千问的聊天模型交互(专门处理对话场景)
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage  # 聊天类型 : 系统消息 人类消息 AI消息
from dotenv import  load_dotenv

#1.
load_dotenv()

#2.实例化通义千问聊天模型
model=ChatTongyi(model=os.getenv("model_name"),api_key=os.getenv("api_key"))

#3.定义聊天消息
#messages ：1
# messages =[
#     HumanMessage(content="请帮我讲一个笑话")  #人在web界面输入的字符串
# ]

#messages 2
# messages =[
#     SystemMessage(content="你是笑话大师"),
#     HumanMessage(content="请帮我讲一个笑话,至少让我笑10分钟")  #人在web界面输入的字符串
# ]

#messages 3
messages =[
    SystemMessage(content="你是笑话大师"),
    HumanMessage(content="请帮我讲一个笑话,至少让我笑10分钟"),  #人在web界面输入的字符串
    AIMessage(content="哈哈哈哈哈哈哈哈哈哈哈哈哈啊哈"),
    HumanMessage(content="再给我讲一个笑话")

]

#4.调用模型 获取结果
result=model.invoke(messages)

#5.
print(result.content)