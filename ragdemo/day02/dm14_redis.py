"""
演示redis数据是否ok
"""
import redis

client=redis.Redis(host="localhost",port=6379,decode_responses=True,password='1234')
#读写测试
#写  向redis种写入一组键值对信息:{"key":"hello world!"}
client.set("test_key","hello redis")

#读取
value=client.get("test_key")
print(f"redis_value:{value}")