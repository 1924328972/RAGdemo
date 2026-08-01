import json
import logging

import redis

from edu_rag_all_model.redis_lession.base import Config

#1.创建日志记录器,以当前模块的名称命名
logger=logging.getLogger(__name__)
#2.设置日志级别和输出格式
logging.basicConfig(level=logging.INFO,format='%(asctime)s -  %(levelname)s - %(message)s')


#todo 1 定义redis客户端
class RedisClient():
    def __init__(self):
        self.logger=logger
        try:
            #2.初始化redis客户端
            self.client=redis.StrictRedis(host=Config.REDIS_HOST,
                              port=Config.REDIS_PORT,
                              password=Config.REDIS_PASSWORD,
                              db=Config.REDIS_DB,
                              decode_responses=True
                              )

        except Exception as e:
            self.logger.error(f"redis连接失败:{e}")
            #重新抛出异常
            raise

    def set_data(self,key,value):
        try:
            #1.调用redis客户端中的set方法，存储键值对

            self.client.set(key,json.dumps( value,ensure_ascii=False))
            print(f"存储成功:{key}:{value}")
        except Exception as e:
            print(f"存储失败:{e}")
    def get_data(self,key):
        try:
            value=self.client.get(key)
            print(f"redis_value:{value}")
        except Exception as e:
            print(f"获取失败:{e}")
    def delete_data(self,key):
        try:
            result=self.client.delete(key)
            if result==1:
                print(f"删除成功:{key}")
            else:
                print(f"删除失败:{key}")
        except Exception as e:
            print(f"删除失败:{e}")


if __name__ == '__main__':
    redis_client=RedisClient()
    value={"name":"黑马程序员","age":20}
    key="itcast"
    redis_client.set_data(key,value)