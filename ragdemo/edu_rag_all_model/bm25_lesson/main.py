import logging
from retrieval.bm25_search import BM25Search
#1.创建日志记录器,以当前模块的名称命名
logger=logging.getLogger(__name__)
#2.设置日志级别和输出格式
logging.basicConfig(level=logging.INFO,format='%(asctime)s -  %(levelname)s - %(message)s')

#todo 2 定义主函数
def main():
    # 1.定义用于测试文档
    documents = ['你喜欢编程吗?', '我喜欢编程的']
    # 2.实例化bm25_model检索类,传入原始文档
    bm25_model = BM25Search(documents)
    # 3.定义测试查询语句
    query = "他喜欢编程"
    # 4.调用检索方法,传入查询语句和返回最相似的文档数量
    doc,score = bm25_model.search(query)

    #5.根据检测结果输出日志
    if doc:
        logger.info(f"查询完成！查询：{query}最相似的文档为:{doc},相似度为:{score}")
    else:
        logger.error("检索失败!")

if __name__ == '__main__':
    main()