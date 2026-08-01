import os
from langchain_community.chat_models.tongyi import ChatTongyi  # 调用千问聊天模型

# 创建聊天场景的用户提示词模板  用户消息模板  系统模板
from langchain_core.prompts import ChatPromptTemplate, HumanMessagePromptTemplate, SystemMessagePromptTemplate
from langchain_core.messages import HumanMessage, SystemMessage
from dotenv import load_dotenv

# 1.
load_dotenv()

# 2.定义系统消息模板(AI角色)
system_str = "你是取名专家"
# 把上述的系统消息 -> 系统消息模板对象
system_template = SystemMessagePromptTemplate.from_template(system_str)

# 3.定义用户消息模板(用户输入的模板)
human_str = "我的邻居姓{lastname},生了一个儿子,给他的儿子起名字."
# 把上述的用户消息 -> 用户消息模板对象
human_template = HumanMessagePromptTemplate.from_template(human_str)

# 4.将系统消息模板 和用户消息模板  组合->构建完整的聊天提示模板(对象)
chat_prompt_template = ChatPromptTemplate.from_messages([system_template, human_template])

# 5.给提示词模板占位符传递动态参数
prompt = chat_prompt_template.format_messages(lastname="金")

# 6. 实例化模型,获取调用结果
model=ChatTongyi(api_key=os.getenv("api_key"))

result=model.invoke(prompt)

print(f"result：{result}")
print(f"result：{result.content}")

