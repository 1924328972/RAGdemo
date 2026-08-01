import os
from langchain_community.agent_toolkits.load_tools import load_tools, get_all_tool_names
from langchain.agents import initialize_agent, AgentType
from langchain_community.chat_models.tongyi import ChatTongyi
from dotenv import load_dotenv

# todo 1  查看langchain支持的所有的工具
# print(get_all_tool_names())

# todo 2 使用代理 结合工具完成具体任务
# 1.加载环境变量
load_dotenv()
# 2.实例化通义模型
model = ChatTongyi(model=os.getenv("model_name"),api_key=os.getenv("api_key"))

# print(model.invoke("hello"))
# 3.加载所需工具
# wikipedia：基于维基百科知识(从外部获取知识)
# llm-math：用于数学计算的
tools = load_tools(tool_names=['bing-search'])

# 4.创建代理(代理=大脑+工具+策略),协调模型和工具完成核心组件
# 参1:代理可用的工具列表
# 参2:代理使用推理模型
# 参3:代理类型,零样本反应描述 -> 无需实例,通过工具描述决定使用方式
# 参4:是否打印代理执行的过程
agent=initialize_agent(tools, model, AgentType.ZERO_SHOT_REACT_DESCRIPTION, verbose=True)

#5. 定义任务,并让代理执行推理
prompt="2+2"

result=agent.invoke(prompt)

print(f"result：{result}")
