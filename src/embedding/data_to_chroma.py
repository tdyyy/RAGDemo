import chromadb
from chromadb.utils import embedding_functions

from embedding.sentence import vectorize_data
from mysql.DataQuery import get_user_sleep, structure_data
from config_manager import CONFIG

# 假设你已经成功运行了第一步的代码，并得到了 final_vector_data
# final_vector_data 应该是一个列表，每个元素类似这样：
# {'user_id': 123, 'text': '...', 'vector': [0.1, 0.2, ...]}
final_vector_data = []
sleep_records = get_user_sleep(1)
if sleep_records:
    text_list = structure_data(sleep_records)
    final_vector_data = vectorize_data(text_list)

# 初始化 Chroma 客户端
# chroma_client = chromadb.PersistentClient(path="chroma_data") # 如果你想数据持久化，可以使用这一行
# chroma_client = chromadb.Client() # 内存模式，适合快速测试
chroma_client = chromadb.HttpClient(host=CONFIG['chromadb.host'],port=CONFIG['chromadb.port']) # 独立部署

# 创建一个 embedding function，用于查询时的向量化
# 这里的模型需要和之前向量化数据时使用的模型保持一致，都是 BGE-M3
bge_m3_ef = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="BAAI/bge-m3")

# 创建一个集合 (Collection)
# 如果集合已存在，get_or_create_collection 会直接返回它
collection_name = "user_records_collection"
collection = chroma_client.get_or_create_collection(
    name=collection_name,
    embedding_function=bge_m3_ef  # 指定用于向量化的模型
)

# 准备好要添加到数据库的数据
documents = [item['text'] for item in final_vector_data]
embeddings = [item['vector'] for item in final_vector_data]
metadatas = [{'date':item['date']} for item in final_vector_data]
# 每个文档都需要一个唯一的ID，我们可以用 user_id 和索引来组合
ids = [str({item['id']}) for i, item in enumerate(final_vector_data)]

# 将数据添加到集合中
try:
    collection.add(
        documents=documents,
        embeddings=embeddings,
        ids=ids,
        metadatas= metadatas
    )
    print(f"\n成功将 {len(documents)} 条记录添加到 '{collection_name}' 集合中。")
except Exception as e:
    print(f"添加数据时出错: {e}")

# 接下来，我们可以测试一下是否能检索到数据
# 假设我们要检索用户123的睡眠记录
test_query_text = "用户1704770873025675265在2023-09-23的睡眠记录怎么样"

# Chroma 会自动使用我们定义的 BGE-M3 模型将查询文本向量化，然后进行检索
results = collection.query(
    query_texts=[test_query_text],
    n_results=1 # 我们只检索最相关的一条
)

# 打印检索结果
print("\n测试检索结果:")
print(results)