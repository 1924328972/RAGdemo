from pymilvus import MilvusClient


def operator_db():
    # 1.测试milvus客户端
    client = MilvusClient(uri="http://localhost:19530")
    # 2.创建一个milvus_ demo的数据库
    databases=client.list_databases()
    if "milvus_demo" not in databases:
        client.create_database(db_name="milvus_demo")
        print(f"创建数据库成功")
    else:
        client.using_database(db_name="milvus_demo")
        print(f"使用数据库成功")
        return client
if __name__=='__main__':
    client=operator_db()
    print(f"查看连接milvus的对象:{client}")
    print(f"查看所有的数据库:{client.list_databases()}")