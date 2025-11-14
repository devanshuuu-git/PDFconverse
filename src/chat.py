from langchain_openai import AzureOpenAIEmbeddings
from dotenv import load_dotenv
from openai import AzureOpenAI
from langchain_qdrant import QdrantVectorStore
import os
load_dotenv()

azure_client = AzureOpenAI(
    api_key=os.getenv('AZURE_OPENAI_API_KEY'),
    api_version=os.getenv('AZURE_API_VERSION'),
    azure_endpoint=os.getenv('AZURE_OPENAI_ENDPOINT')
)

embedding_model = AzureOpenAIEmbeddings(
    azure_endpoint=os.getenv('AZURE_OPENAI_ENDPOINT'), 
    api_key=os.getenv('AZURE_OPENAI_API_KEY'),
    azure_deployment="text-embedding-ada-002", 
    model="text-embedding-ada-002",
    api_version=os.getenv('AZURE_API_VERSION')
)

vector_db = QdrantVectorStore.from_existing_collection(
    url="http://localhost:6333",
    embedding=embedding_model,
    collection_name="Chat with PDF"
)

# User query
user_query = input("Enter your query : ")


# Find relevant chunks from the vector database
search_result = vector_db.similarity_search(query=user_query)

context = "\n\n\n".join([
        f"Page Content: {result.page_content}\n"
        f"Page Number: {result.metadata['page_label']}\n"
        f"File Location: {result.metadata['source']}"
        for result in search_result])


SYSTEM_PROMPT = f"""
You are a helpfull AI Assistant who answers user query based on the available
context retrieved from a PDF file along with page_contents and page number.

You should only answer the user based on the following context and navigate the
user to open the right page number to know more.

Context:
{context}
"""

response = azure_client.chat.completions.create(
    model=os.getenv('AZURE_MODEL_NAME1'),
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content":user_query}
    ]
)

print(f"🤖: {response.choices[0].message.content}")


