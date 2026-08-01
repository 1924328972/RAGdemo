from edu_rag_all_model.logging_lesson.utils.logger import setup_logger




#todo 1 调用函数，创建一个名字为AI的日志记录器
logger=setup_logger("AI")
def say():
   print("我启动了")
   return 23
def main():
    logger.info("程序启动")
    result = say()
    if result:
        logger.info("程序正常结束")
    else:
        logger.error("程序异常结束")

    logger.info("程序结束")
if __name__ == '__main__':
    
   say()
   main()