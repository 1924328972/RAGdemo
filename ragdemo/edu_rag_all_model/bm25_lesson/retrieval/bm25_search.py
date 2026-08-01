import jieba #对中文文档和查询进行分词(BM25模型基于分词结果计算相似度)
from rank_bm25 import BM25L  #用于构建BM25检索模型(适用于:短文本,对长文本也有很好的适配)
import logging   #用于记录模型初始化，检索过程的日志



#todo 1 配置日志记录器

#1.创建日志记录器,以当前模块的名称命名
logger=logging.getLogger(__name__)
#2.设置日志级别和输出格式
logging.basicConfig(level=logging.INFO,format='%(asctime)s -  %(levelname)s - %(message)s')

#todo 2 定义BM25检索类(封装文档分词,模型初始化,查询检索功能)
class BM25Search():
    #2.初始化方法,接受文档集,完成分词和模型实例化
    def __init__(self,documents):
        #1.存储原始文档集
        self.documents=documents
        #2.对原始文档进行分词
        self.tokenized_docs=[jieba.lcut(doc) for doc in documents]
        #3.实例化BM25L模型,传入分词后的文档列表
        self.bm25=BM25L(self.tokenized_docs)
        #4.记录INFO信息,提示模型初始化完成   (INFO信息会短暂存储在内存中)
        logger.info("BM25模型初始化完成")
    #3.定义检索方法,接受查询语句和返回最相似的文档数量
    def search(self,query):
        #1.对查询语句进行中文分词
        query_tokens=jieba.lcut(query)
        #2.计算查询与每个文档BM25相似度分(返回分数列表,输入和输出文档一致)
        scores=self.bm25.get_scores(query_tokens)
        print(f"scores:{scores}")
        #3.找分数最高的文档索引
        best_idx=scores.argmax()
        print(f"best_idx:{best_idx}")
        #4.返回最相似的文档
        best_score=scores[best_idx]
        best_doc=self.documents[best_idx]

        #5.INFO日志
        logger.info(f"检索完成！查询：{query}最相似的文档为:{best_doc},相似度为:{best_score}")
        #6.返回最佳的匹配结果
        return best_doc,best_score
#todo 3 程序入口 (测试BM25检索功能)
if __name__ == '__main__':
    #1.定义用于测试文档
    documents=['你喜欢编程吗?','我喜欢编程的']
    #2.实例化bm25_model检索类,传入原始文档
    bm25_model=BM25Search(documents)
    #3.定义测试查询语句
    query="他喜欢编程"
    #4.调用检索方法,传入查询语句和返回最相似的文档数量
    results=bm25_model.search(query)