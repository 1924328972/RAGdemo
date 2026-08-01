"""
通过演示pymilvus和milvus数据库相连
"""
import random

from pymilvus import MilvusClient, DataType, AnnSearchRequest, WeightedRanker

# 1.配置数据库的连接
client = MilvusClient(uri="http://localhost:19530")


# todo 1 定义操作数据库，处理连接和数据库管理方式
def operator_db():
    # 2.处理milvus_demo数据库，有就使用，没有就创建
    databases = client.list_databases()
    if "milvus_demo" not in databases:
        # 走到这里说明数据库不存在，就创建数据库
        client.create_database(db_name="milvus_demo")
        print("创建数据库成功!")
    # 3.走到这里说明milvus_demo肯定存在直接使用即可
    client.use_database(db_name="milvus_demo")
    print("使用数据库成功!")
    return client


def operate_collection():
    # 1.定义集合的表结构(schema) schema 规定collection里面包含哪些字段,个字段数据类型,约束
    # 配置数据库的连接
    # 参1:主键字段需要手段赋值(不自动生成)
    # 参2:允许插入未在schema中定义的额外字段(字段会以json格式存储在$mate中)
    schema = client.create_schema(auto_id=False, enable_dynamic_field=True)
    # 向schema添加具体的字段(相当于表中的列)
    # 主键字段  主键名:id 类型:64位整数
    schema.add_field(field_name="id", datatype=DataType.INT64, is_primary=True)
    # 向量字段  字段名:vector 类型:浮点型  该向量的维度为5   ->milvus中用于向量检索的核心字段
    schema.add_field(field_name="vector", datatype=DataType.FLOAT_VECTOR, dim=5)
    # 标量字段
    schema.add_field(field_name="scalar", datatype=DataType.VARCHAR, max_length=256, description="标量字段")
    # 创建集合(即milvus中的表) 集合名demo_v1
    client.create_collection(collection_name="demo_v1", schema=schema)
    print("创建集合成功!")


# todo 3 创建 index
def operate_index():
    # 场景1 :为向量字段添加索引
    # 1.初始化索引参数配置对象，设置索引相关参数
    prepare_params = client.prepare_index_params()
    # #2.配置向量字段索引信息
    # #参1:字段名  参2:索引类型(FLAT,IVF_FLAT,IVF_SQ8,IVF_PQ,HNSW)  参3:向量相似度甲酸方式  参4:索引名称
    # prepare_params.add_index(field_name="vector",index_type="",metric_type="COSINE",index_name="vector_index")
    # #3.执行索引创建
    # client.create_index(collection_name="demo_v1",index_params=prepare_params)
    # print("创建索引成功!")
    # 场景2 :查看索引信息
    # 1.列出集合
    res1 = client.list_indexes(collection_name="demo_v1")
    print(f"索引名：{res1}")
    # 2.查看指定索引的详细配置
    res2 = client.describe_index(collection_name="demo_v1", index_name="vector_index")
    print(f"索引详细配置：{res2}")
    # 场景3:milvus的加载与释放
    # 1.查看当前加载状态 默认未加载
    print(f"当前加载状态：{client.get_load_state(collection_name='demo_v1')}")
    # 2.将状态改为可加载
    client.release_collection("demo_v1")
    print(f"当前加载状态：{client.get_load_state(collection_name='demo_v1')}")
    print("*" * 89)
    # 小结写(insert/delete) 永远可以做 读(query/search) 必须先load
    # #在milvus中集合必须处于加载状态，才能去执行搜索和查询操作，否则会报错
    # 未加载=可写不可读
    # 场景4:删除索引
    # 参1:要删除的索引集合名字  参2：要被删除的索引名字
    client.drop_index(collection_name="demo_v1", index_name="vector_index")
    # 场景5:给标量字段添加索引
    prepare_params.add_index(field_name="scalar", index_type="", index_name="scalar_index")
    # 2.执行索引创建操作
    client.create_index(collection_name="demo_v1", index_params=prepare_params)
    # 3.查看索引信息
    print(f"索引名：{client.list_indexes(collection_name='demo_v1')}")


# todo 5 表数据(实体对象)的增删改查
def operate_entity():
    # 场景1:创建collection集合(milvus)
    # # 1.直接创建集合,无需提前定义schema 简化版  注意:这里有字段因为默认两个 id vector
    # client.create_collection(collection_name="demo_v2", dimension=5, metric_type="IP")
    # # 场景2:向集合中添加数据
    # # id , vector color:动态标量字段
    # data = [
    #     {"id": 0, "vector": [0.3580376395471989, -0.6023495712049978, 0.18414012509913835, -0.26286205330961354,
    #                          0.9029438446296592], "color": "pink_8682"},
    #     {"id": 1, "vector": [0.19886812562848388, 0.06023560599112088, 0.6976963061752597, 0.2614474506242501,
    #                          0.838729485096104], "color": "red_7025"},
    #     {"id": 2, "vector": [0.43742130801983836, -0.5597502546264526, 0.6457887650909682, 0.7894058910881185,
    #                          0.20785793220625592], "color": "orange_6781"},
    #     {"id": 3, "vector": [0.3172005263489739, 0.9719044792798428, -0.36981146090600725, -0.4860894583077995,
    #                          0.95791889146345], "color": "pink_9298"},
    #     {"id": 4, "vector": [0.4452349528804562, -0.8757026943054742, 0.8220779437047674, 0.46406290649483184,
    #                          0.30337481143159106], "color": "red_4794"},
    #     {"id": 5, "vector": [0.985825131989184, -0.8144651566660419, 0.6299267002202009, 0.1206906911183383,
    #                          -0.1446277761879955], "color": "yellow_4222"},
    #     {"id": 6, "vector": [0.8371977790571115, -0.015764369584852833, -0.31062937026679327, -0.562666951622192,
    #                          -0.8984947637863987], "color": "red_9392"},
    #     {"id": 7, "vector": [-0.33445148015177995, -0.2567135004164067, 0.8987539745369246, 0.9402995886420709,
    #                          0.5378064918413052], "color": "grey_8510"},
    #     {"id": 8, "vector": [0.39524717779832685, 0.4000257286739164, -0.5890507376891594, -0.8650502298996872,
    #                          -0.6140360785406336], "color": "white_9381"},
    #     {"id": 9, "vector": [0.5718280481994695, 0.24070317428066512, -0.3737913482606834, -0.06726932177492717,
    #                          -0.6980531615588608], "color": "purple_4976"}]
    # #2.执行insert操作
    # client.insert(collection_name="demo_v2", data=data)
    #3.执行upsert操作(insert+update)存在就更新,不存在就插入
    # client.upsert(collection_name="demo_v2", data=data)
    # print("插入数据成功")
    #场景3:给集合创建分区
    #1.创建分区(分区用于集合对数据分类存储,方便管理)
    # client.create_partition(collection_name="demo_v2",partition_name="partitionA")
    # #场景4:给指定分区添加数据
    # #准备插入分区的数据
    # data = [
    #     {"id": 10, "vector": [-0.5570353903748935, -0.8997887893201304, -0.7123782431855732, -0.6298990746450119,
    #                           0.6699215060604258], "color": "red_1202"},
    #     {"id": 11, "vector": [0.6319019033373907, 0.6821488267878275, 0.8552303045704168, 0.36929791364943054,
    #                           -0.14152860714878068], "color": "blue_4150"},
    #     {"id": 12, "vector": [0.9483947484855766, -0.32294203351925344, 0.9759290319978025, 0.8262982148666174,
    #                           -0.8351194181285713], "color": "orange_4590"},
    #     {"id": 13, "vector": [-0.5449109892498731, 0.043511240563786524, -0.25105249484790804, -0.012030655265886425,
    #                           -0.0010987671273892108], "color": "pink_9619"},
    #     {"id": 14, "vector": [0.6603339372951424, -0.10866551787442225, -0.9435597754324891, 0.8230244263466688,
    #                           -0.7986720938400362], "color": "orange_4863"},
    #     {"id": 15, "vector": [-0.8825129181091456, -0.9204557711667729, -0.935350065513425, 0.5484069690287079,
    #                           0.24448151140671204], "color": "orange_7984"},
    #     {"id": 16, "vector": [0.6285586391568163, 0.5389064528263487, -0.3163366239905099, 0.22036279378888013,
    #                           0.15077052220816167], "color": "blue_9010"},
    #     {"id": 17, "vector": [-0.20151825016059233, -0.905239387635804, 0.6749305353372479, -0.7324272081377843,
    #                           -0.33007998971889263], "color": "blue_4521"},
    #     {"id": 18, "vector": [0.2432286610792349, 0.01785636564206139, -0.651356982731391, -0.35848148851027895,
    #                           -0.7387383128324057], "color": "orange_2529"},
    #     {"id": 19, "vector": [0.055512329053363674, 0.7100266349039421, 0.4956956543575197, 0.24541352586717702,
    #                           0.4209030729923515], "color": "red_9437"}
    # ]
    # #3.向指定的分区执行upsert操作
    # client.upsert(collection_name="demo_v2", data=data, partition_name="partitionA")
    # print("插入数据成功")
    #场景5:删除集合
    #按过滤器条件删除(不指定分区，默认遍历整个集合)
    res=client.delete(collection_name="demo_v2",filter="id in [12,5,6]")
    print(res)

#todo 6 表数据(实体对象)的简单查询
def operate_query():
    #场景1:单一向量查询(根据单个向量找相似结果)
    # result1=client.search(collection_name="demo_v2",#集合名称
    #               data=[[0.19886812562848388, 0.06023560599112088, 0.6976963061752597, 0.2614474506242501, 0.838729485096104]],#查询向量
    #               limit=2,#返回结果数量
    #               search_params={"metric_type":"IP"},#指定距离度量方式
    #               output_fields=["color","id","vector"]#指定返回的字段
    #               )
    # print(f"result1:{result1}")
    # print("*"*50)

    #场景2 :批量向量查询(根据多个向量找相似结果)
    # res = client.search(collection_name='demo_v2',
    #                     data=[[0.19886812562848388, 0.06023560599112088, 0.6976963061752597, 0.2614474506242501,
    #                            0.838729485096104],
    #                           [0.3172005263489739, 0.9719044792798428, -0.36981146090600725, -0.4860894583077995,
    #                            0.95791889146345]],
    #                     limit=2,
    #                     search_params={"metric_type": "IP"},
    #                     output_fields=["id", 'vector'])  # search_params是在查询时执行距离计算方式，如果定义索引的时候，已经制定了方式可以不写
    # print(res)  #返回4条，第一个向量的最相似的两条，第二个向量最相似的2条



    #场景3：分区搜索,仅在指定分区中搜索
    # result3 = client.search(collection_name="demo_v2",  # 集合名称
    #                         data=[[0.19886812562848388, 0.06023560599112088, 0.6976963061752597, 0.2614474506242501,
    #                                0.838729485096104]],  # 查询向量
    #                         limit=2,  # 返回结果数量
    #                         search_params={"metric_type": "IP"},  # 指定距离度量方式
    #                         partition_names=["partitionA"]
    #                         )
    # print(f"result1:{result3}")
    # print("*" * 50)


    #场景4: 指定输出字段搜索(仅返回需要的字典,减少数据量),仅在指定分区内查找结果



    #场景5: 带过滤条件的搜索(先过滤,在找相似结果)
    # result1 = client.search(collection_name="demo_v2",
    # # 集合名称
    #               data=[[0.19886812562848388, 0.06023560599112088, 0.6976963061752597, 0.2614474506242501, 0.838729485096104]],#查询向量
    #               limit=2,#返回结果数量
    #               search_params={"metric_type":"IP"},#指定距离度量方式
    #               output_fields=["color","id"],#指定返回的字段
    #                         
    #               )
    # print(f"result1:{result1}")
    # print("*"*50)



    #场景6:范围搜索(仅返回相似度在指定范围的结果)
    search_params = {
        "metric_type": "IP",
        "params": {
            "radius": 0.8,
            "range_filter":1,            #搜索范围的下限,相似度>=0.8<=1.0
            "exclusive": False
        }
    }
    result1 = client.search(collection_name="demo_v2",
                            # 集合名称
                            data=[[0.19886812562848388, 0.06023560599112088, 0.6976963061752597, 0.2614474506242501,
                                   0.838729485096104]],  # 查询向量
                            limit=2,  # 返回结果数量
                            search_params=search_params,  # 指定距离度量方式
                            output_fields=["color", "id"],  # 指定返回的字段

                            )
    print(f"result1:{result1}")
    print("*"*50)


#todo 7 表数据(实体对象)的混合查询->准备动作(数据)
def complex_query_add_data():
    #------------场景1:定义集合schama(包含多个向量的字段的表结构)------------
    #1.创建集合的schema禁用动态字段(仅允许使用预定义字段)只能使用你再schema中定义的字段
    schema=client.create_schema(enable_dynamic_field=False)
    #2.1主键字段film_id(电影id)64位 标记为主键
    schema.add_field(field_name='film_id', datatype=DataType.INT64, is_primary=True)
    #2.2向量字段filmVector(电影特征向量) 浮点型向量 向量维度5
    schema.add_field(field_name='filmVector', datatype=DataType.FLOAT_VECTOR, dim=5)  # 向量字段
    #2.3向量字段posterVector(电影海报特征向量)
    schema.add_field(field_name="posterVector", datatype=DataType.FLOAT_VECTOR, dim=5)  # 向量字段
    # ------------场景2:定义多个向量字段的索引------------
    #1.初始化索引参数配置对象
    index_params=client.prepare_index_params()
    #2.fimVector 设置索引
    #参1：创建索引的字段名 参2:索引类型 参3：相似度度量方式(欧式距离) 参4：索引参数配置对象（ivf索引参数，聚类数量128）
    index_params.add_index(field_name="filmVector", index_type="IVF_FLAT", metric_type="L2",params={"nlist": 128})
    index_params.add_index(field_name="posterVector", index_type="", metric_type="COSINE")

    # ------------场景3：创建包含多个向量字段的集合(即：milvus表）------------
    client.create_collection(collection_name="demo_v3", schema=schema, index_params=index_params)
    # ------------场景4:生成并插入实体数据(批量添加多条记录)------------
    #1.初始化实体列表(用于存储多条数据)
    entities=[]
    #2.循环生成1000条实体数据
    for _ in range(1000):
        film_id=random.randint(1,10000) #随机生成电影ID
        filmVector=[random.random() for _ in range(5)]
        posterVector=[random.random() for _ in range(5)]
        #3.创建实体字典
        entity={"film_id":film_id, "filmVector":filmVector, "posterVector":posterVector}
        entities.append(entity)

    #3.打印实体 数据和第一个实体数据，验证数据生成结果
    print(f"实体数据:{len(entities)}")
    print(f"第一条实体数据:{entities[0]}")
    #4.执行插入数据(批量插入)
    client.upsert(collection_name="demo_v3", data=entities)
    print(f"数据插入成功")


#todo 8 表查询(实体对象)的混合检索->代码实现
def complex_query():
# ------------场景1:多向量字段混合检索(合并多个搜索结果)------------
    query_filmVector = [
        [0.8896863042430693, 0.370613100114602, 0.23779315077113428, 0.38227915951132996, 0.5997064603128835]]
    # 1.创建第一个请求搜索对象
    search_params = {
        "data": query_filmVector,
        "anns_field": "filmVector",
        "param": {"metric_type": "L2","nprobe":10},  #与索引一致，使用欧式距离，IVF索引参数(查询钱10个醉相思的簇)
        "limit":2   #该字段搜索最多返回2条结果
}
    request_1=AnnSearchRequest(**search_params)
# 2.创建第二个请求搜索对象
    query_posterVector = [[0.02550758562349764, 0.006085637357292062, 0.5325251250159071, 0.7676432650114147, 0.5521074424751443]]
    sparse_search_params = {"data": query_posterVector,
                            "anns_field": "posterVector",
                            # 该参数值必须与集合模式中使用的值相同。
                            "param": {"metric_type": "COSINE"},
                            "limit": 2
                            }
    request_2 = AnnSearchRequest(**sparse_search_params)
    #3.配置混合检索(即:合并两个字段的搜索结果)
    #3.1组合多个请求对象
    reqs=[request_1,request_2]
    #3.2定义排序器(加权排序   0.7,   0.4)
    ranker=WeightedRanker(request_1,0.7,request_2,0.4)
    #4.执行混合查询
    outputs=client.hybrid_search(
                        collection_name="demo_v3",
                         reqs=reqs,  #要执行多个搜索请求列表
                         ranker=ranker,
                         limit=2,
                         output_fields=["film_id","filmVector","posterVector"]
                    )  #用于合并请求列表
# 5.打印混合搜索结果
    print(f"混合检索结果:{outputs}")


if __name__ == '__main__':
    # operator_db()
    # operate_collection()
    #     operate_index()
    # operate_entity()
    # operate_query()
    # complex_query_add_data()
    complex_query()