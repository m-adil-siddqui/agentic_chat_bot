import os
from openai import OpenAI
import chromadb
from chromadb.utils import embedding_functions

# Initialize clients
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
chroma_client = chromadb.Client()


# Create or get a local collection
collection = chroma_client.get_or_create_collection(
    name='docs',
    embedding_function=embedding_functions.OpenAIEmbeddingFunction(
        api_key=os.getenv("OPENAI_API_KEY"),
        model_name="text-embedding-3-small"
    )
)

# 🧩 Step 1: Load and index documents
def load_documents(folder="data"):
    docs = []
    for filename in os.listdir(folder):
        path = os.path.join(folder, filename)
        if(os.path.isfile(path) and path.endswith(".txt")):
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
                docs.append((filename, content))
    return docs


def index_documents():
    docs = load_documents()
    for i, (fname, text) in enumerate(docs):
        collection.add(
            documents=[text],
            ids=[f"doc_{i}"],
            metadatas=[{"source": fname}]
        )
    print(f"Indexed {len(docs)} documents.")


 # 🧠 Step 2: Retrieve relevant info
def retrieve_content(query, top_k=2):
    results = collection.query(
        query_texts=[query],
        n_results=top_k
    )   
    contexts = [doc for doc in results["documents"][0]]
    return "\n\n".join(contexts)
        
    


