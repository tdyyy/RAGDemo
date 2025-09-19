import chromadb
from chromadb.utils import embedding_functions

from config_manager import CONFIG

chroma_client = chromadb.HttpClient(host=CONFIG['chromadb.host'], port=CONFIG['chromadb.port'])  # 独立部署

def get_sleep_result(question:str):
    bge_m3_ef = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="BAAI/bge-m3")
    collection_name = "user_records_collection"
    collection = chroma_client.get_or_create_collection(
        name=collection_name,
        embedding_function=bge_m3_ef  # 指定用于向量化的模型
    )
    # Chroma 会自动使用我们定义的 BGE-M3 模型将查询文本向量化，然后进行检索
    results = collection.query(
        query_texts=[question],
        n_results=5 # 我们只检索最相关的一条
    )
    # 打印检索结果
    print("\n测试检索结果:")
    print(results)

def del_chroma():
    collection_name = "user_records_collection"
    collection = chroma_client.get_or_create_collection(
        name=collection_name,
    )
    collection.delete(ids=[
            "{1706398185163444225}",
            "{1706458585762484225}",
            "{1706458585787650049}",
            "{1706398185121501185}",
            "{1705394256799715329}"
        ])
    count = collection.count()
    print(count)
question_str = "睡眠记录怎么样"
get_sleep_result(question_str)
# del_chroma()