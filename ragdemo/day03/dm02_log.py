"""
演示python中logging日志包的用法
"""

import logging #用于实现日志记录功能(理解为：替代print调试,支持多级别输出)
#todo 1 log基本使用

def dm01():
    #调用baseConfig配置日志的基础设置(仅配置一次,全局生效)
    logging.basicConfig(level=logging.INFO)
    #2.创建日志记录器 指定:日志记录器的名字
    logger=logging.getLogger("jnone")
    #3.记录不同日志级别
    logger.debug("this is a debug log ,调试信息，通常用于开发")
    logger.info("this is a info log ,程序运行正常")
    logger.warning("this is a warning log ,可能有一些小问题")
    logger.error("this is a error log ,发生错误")
    logger.critical("this is a critical log ,严重错误")
    print("Hello world")
    
#todo 2 自定义日志格式(配置包含详细信息的日志输出格式)
def dm02():
    #1.调用baseConfig配置日志的基础设置, 指定:输出级别,自定义格式
    logging.basicConfig(level=logging.INFO,
                        #        日志记录时间    日志记录级别    日志记录内容     日志记录文件名         日志记录行号         日志记录信息
                        format="%(asctime)s - %(name)s - %(levelname)s - %(filename)s-%(name)s-Line:%(lineno)d-%(message)s")

    #2.创建名字为jnone的日志记录器
    logger=logging.getLogger("jnone")
    #3.按照自定义的日志记录格式输出
    logger.debug("this is a debug log ,调试信息，通常用于开发")
    logger.info("this is a info log ,程序运行正常")
    logger.warning("this is a warning log ,可能有一些小问题")
    logger.error("this is a error log ,发生错误")
    logger.critical("this is a critical log ,严重错误")
    
    
#todo 3 指定日志输出到文件中保存(将日志内容写入文件,而非仅在控制台输出)
def dm03():
    #1.配置日志,指定输出到文件相关参数
    logging.basicConfig(level=logging.INFO,
                        format="%(asctime)s - %(name)s - %(levelname)s -%(message)s)",
                        filename="app.log",
                        filemode="a",
                        encoding="utf-8"
                        )
    # 3.按照自定义的日志记录格式输出
    logger=logging.getLogger("jnone")
    logger.debug("this is a debug log ,调试信息，通常用于开发")
    logger.info("this is a info log ,程序运行正常")
    logger.warning("this is a warning log ,可能有一些小问题")
    logger.error("this is a error log ,发生错误")
    logger.critical("this is a critical log ,严重错误")



#todo 4 将日志即输出到控制台，也保存到文件中(实现日志的双输出:控制台实时查看+文件持久化保存)
def dm04():
    #1.创建日志记录器(核心对象:用于管理日志处理器和日志级别)并且设置日志级别
    logger=logging.getLogger("jnone")
    logger.setLevel(logging.INFO)

    #2.创建控制台处理器(用于将日志输出到控制台)
    console_handler=logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    #3.创建文件处理器(用于将日志输出到文件中)
    file_handler=logging.FileHandler("app.log",encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    
    #4.定义统一输出格式(控制:控制台日志和文件日志都会按照此格式显示)
    formatter=logging.Formatter("%(asctime)s -%(levelname)s -%(message)s)")
    
    #5.为两个处理器分别绑定日志格式 
    console_handler.setFormatter(formatter) 
    file_handler.setFormatter(formatter)
    
    #6.将处理器添加到日志记录器中
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)
    
    
    #7.输出不同级别的日志(验证双路输出的效果)
    logger.debug("this is a debug log ,调试信息，通常用于开发")
    logger.info("this is a info log ,程序运行正常")
    logger.warning("this is a warning log ,可能有一些小问题")
    logger.error("this is a error log ,发生错误")
    logger.critical("this is a critical log ,严重错误")

if __name__ == '__main__':
    # dm01()
    # dm02()
    # dm03()
    dm04()