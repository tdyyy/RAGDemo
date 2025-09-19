import os
import chromadb
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# 步骤1 & 2: 假设你已经有了一个填充好的 Chroma 集合
# 这里我们直接连接到之前创建的集合，如果你之前使用了持久化模式，请保持路径一致
client = chromadb.PersistentClient(path="./chroma_data") # 或者 chromadb.Client() 如果是内存模式
collection_name = "user_records_collection"
collection = client.get_collection(name=collection_name)

# 步骤3: 核心 - 构建 RAG 管道

# 1. 设置环境变量，方便 LangChain 调用 OpenAI
# ⚠️ 请将 'YOUR_OPENAI_API_KEY' 替换成你自己的密钥
os.environ["OPENAI_API_KEY"] = "YOUR_OPENAI_API_KEY"

# 2. 定义检索器 (Retriever)
# 这个检索器知道如何去 Chroma 集合里搜索
retriever = collection.as_retriever(search_kwargs={"k": 3}) # 检索最相关的3条记录

# 3. 定义大模型 (LLM)
# 这里使用 GPT-4o mini，它速度快且价格便宜
llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.5)

# 4. 定义 Prompt 模板
# 这告诉大模型如何使用检索到的数据
prompt_template = """
你是一个专业的健康助手，请根据提供的用户数据，分析并给出有用的建议。
请用友好的、口语化的语言回答用户的问题。
如果你找不到相关信息，请直接说“抱歉，我没有找到您需要的数据。”

用户数据:
{context}

用户问题: {question}

回答:
"""
prompt = PromptTemplate.from_template(prompt_template)

# 5. 将所有组件串联起来，构建 RAG Chain
rag_chain = (
    {"context": retriever, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

# 6. 运行管道，处理用户的查询
def get_user_analysis(user_query: str):
    """
    接收用户查询，运行 RAG 管道并返回分析结果。
    """
    print(f"正在检索数据并请求大模型分析，请稍候...")
    response = rag_chain.invoke(user_query)
    return response

# 示例：用户查询
user_query = "用户a，昨天睡眠记录怎么样？"
response = get_user_analysis(user_query)
print("\n大模型的回答：")
print(response)

# 再来一个查询
user_query_2 = "用户a，上周运动量如何？"
response_2 = get_user_analysis(user_query_2)
print("\n大模型的回答：")
print(response_2)