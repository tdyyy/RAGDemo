from mysql.DataQuery import get_user_sleep, structure_data
from sentence_transformers import SentenceTransformer


# 加载 BGE-M3 模型
model = SentenceTransformer('BAAI/bge-m3')
def vectorize_data(structured_data):
    vectorized_data = []
    # 提取所有文本
    texts = [item['text'] for item in structured_data]

    # 对所有文本进行向量化，这将返回一个numpy数组
    embeddings = model.encode(texts)

    # 把向量和对应的文本及用户ID打包
    for i, item in enumerate(structured_data):
        item['vector'] = embeddings[i].tolist()  # 转换成列表以便存储
        vectorized_data.append(item)

    return vectorized_data



# sleep_records = get_user_sleep(1)
# if sleep_records:
#     text_list = structure_data(sleep_records)
#     final_vector_data = vectorize_data(text_list)
#     print("\n成功向量化数据，前1条记录的向量：")
#     # 打印一条记录的向量，你可以看到它是一个长长的数字列表
#     print(final_vector_data[0]['vector'][:10])  # 只打印前10个数字，因为它很长
#     print("\n整个流程的第一步已完成。")
