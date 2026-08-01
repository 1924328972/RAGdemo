"""
演示如何使用langchain的conversationchain实现,带记忆功能的连续对话
"""
#导包
from langchain.chains.conversation.base import ConversationChain #创建带对话记忆的会话链
from langchain_community.chat_models.tongyi import ChatTongyi
from dotenv import load_dotenv
import os
#加载环境变量
load_dotenv()
#2.实例化模型
model=ChatTongyi(model=os.getenv("model_name"),api_key=os.getenv("api_key"))
#3.实例化会话链
conversation=ConversationChain(llm=model)
#4.第一次调用会话链
result1=conversation.predict(input="小明有1只猫")
print(f"result:{result1}")
#5.第2次调用回话链
result2=conversation.predict(input="小明有2只狗")
print(f"result:{result2}")
#6.第三次调用会话框
result3=conversation.predict(input="小明家一共就多少动物")
print(result3)
#7.打印会话的历史记录
#会话链的记忆缓冲区，存储从第一次回话到第三次回话的对话内容
print(conversation.memory.buffer)