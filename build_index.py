import os
from dotenv import load_dotenv

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_openai import AzureOpenAIEmbeddings

# Load env vars
load_dotenv()

embeddings = AzureOpenAIEmbeddings(
    model=os.getenv("AZURE_OPENAI_EMBEDDING_DEPLOYMENT"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
)

# Get project root (IntraQuery.AI)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Point to docs folder
docs_path = os.path.join(BASE_DIR, "docs")

# Load documents
documents = []

for file in os.listdir(docs_path):
    if file.endswith(".txt"):
        loader = TextLoader(
            os.path.join(docs_path, file),
            encoding="utf-8"
        )
        documents.extend(loader.load())

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = text_splitter.split_documents(documents)

vectorstore = FAISS.from_documents(chunks, embeddings)
vectorstore.save_local("faiss_index")

print("✅ FAISS index created and saved successfully.")