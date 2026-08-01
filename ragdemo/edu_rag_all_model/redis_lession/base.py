
import logging

#todo 1 配置日志记录器

#1.创建日志记录器,以当前模块的名称命名
logger=logging.getLogger(__name__)
#2.设置日志级别和输出格式
logging.basicConfig(level=logging.INFO,format='%(asctime)s -  %(levelname)s - %(message)s')

#todo 2 定义配置类,集中管理redis的链接(避免硬编码)
class Config:
    #1.redis主机&服务器
    REDIS_HOST="localhost"
    REDIS_PORT=6379
    REDIS_PASSWORD="1234"
    REDIS_DB=0


if __name__ == '__main__':
    print(Config.REDIS_PORT)
    print("*"*35)
    #2.实例化对象
    conf=Config()

