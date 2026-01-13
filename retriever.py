import os
from dotenv import load_dotenv
from langchain_openai import AzureOpenAIEmbeddings
# from langchain.embeddings import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

# Load environment variables
load_dotenv()

# Initialize embeddings (same config as build_index.py)
embeddings = AzureOpenAIEmbeddings(
    model=os.getenv("AZURE_OPENAI_EMBEDDING_DEPLOYMENT"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
)

# Load FAISS index
vectorstore = FAISS.load_local("faiss_index", embeddings, allow_dangerous_deserialization=True)


def retrieve_documents(query: str, k: int = 3):
    """
    Retrieve top-k relevant document chunks for a query.
    """
    results = vectorstore.similarity_search(query, k=k)
    return results