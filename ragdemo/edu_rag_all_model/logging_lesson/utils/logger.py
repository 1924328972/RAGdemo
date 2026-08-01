#1导包
import logging  #用于实现日志记录的核心功能
import os

#todo 1 计算日志文件的最终保存路径
#1.
module_path=os.path.abspath(__file__)  #当前脚本的绝对路径

#2.获取当前脚本所在的目录路径
base_path=os.path.dirname(module_path)

#3.获取当前脚本所在目录的上级目录
current_path=os.path.dirname(base_path)
#4.拼接日志的完整路径 即：上级目录+logs文件夹+app.log文件
log_file=os.path.join(current_path,"logs","app.log")
print(f"log_filr:{log_file}")

#todo 2 封装日志配置函数(实现复用双路输出日志)
def setup_logger(name,log_file=log_file):
    """
    创建并返回1个日志记录器，支持日志同时输出到控制台和文件，且避免重复添加处理器
    :param name: 日志记录器的名字
    :param log_file: 日志文件的保存路径
    :return: 日志处理器
    """
    
    #1.确保日志目录存在(避免因为logs文件夹未创建导致文件写入失败)
    # 1.创建日志记录器(核心对象:用于管理日志处理器和日志级别)并且设置日志级别
    logger = logging.getLogger("jnone")
    logger.setLevel(logging.INFO)
    #参1：获取日志文件的父目录 参2:如果目录已存在则返回True
    os.makedirs(os.path.dirname(log_file),exist_ok=True)
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    # 3.创建文件处理器(用于将日志输出到文件中)
    file_handler = logging.FileHandler(log_file,mode="a", encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)

    # 4.定义统一输出格式(控制:控制台日志和文件日志都会按照此格式显示)
    formatter = logging.Formatter("%(asctime)s -%(levelname)s -%(message)s)")

    # 5.为两个处理器分别绑定日志格式
    console_handler.setFormatter(formatter)
    file_handler.setFormatter(formatter)
    #6.判断 如果记录器没有绑定
    if not logger.hasHandlers:
        logger.addHandler(console_handler)
        logger.addHandler(file_handler)