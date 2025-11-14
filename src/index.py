import warnings
warnings.filterwarnings('ignore', category=UserWarning, module='langchain_core._api.deprecation')

from langchain_openai import AzureOpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain_qdrant import QdrantVectorStore
from pathlib import Path
from dotenv import load_dotenv
import os

load_dotenv()

# Path of the pdf
pdf_path = Path(__file__).parent.parent/"data"/"pdfs"/"nodejs.pdf"


#load this file in python program
loader = PyPDFLoader(file_path=pdf_path)
docs = loader.load()



#Split the docs into smaller chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=300
)
chunks = text_splitter.split_documents(documents=docs)


#Vector Embedding
embedding_model = AzureOpenAIEmbeddings(
    azure_endpoint=os.getenv('AZURE_OPENAI_ENDPOINT'), 
    api_key=os.getenv('AZURE_OPENAI_API_KEY'),
    azure_deployment="text-embedding-ada-002", 
    model="text-embedding-ada-002",
    api_version=os.getenv('AZURE_API_VERSION')
)

vector_store = QdrantVectorStore.from_documents(
    documents=chunks,
    embedding=embedding_model,
    url="http://localhost:6333",
    collection_name="Chat with PDF"
)

print("Indexing of documents done...")