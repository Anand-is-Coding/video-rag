from llama_index.core import StorageContext
from llama_index.core import VectorStoreIndex

from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.vector_stores.qdrant import QdrantVectorStore

from qdrant_client import QdrantClient

from dotenv import load_dotenv
import os

load_dotenv()


class VideoRetriever:

    def __init__(self):

        self.client = QdrantClient(
            url=os.getenv("QDRANT_URL"),
            api_key=os.getenv("QDRANT_API_KEY")
        )

        self.embed_model = HuggingFaceEmbedding(
            model_name="sentence-transformers/all-MiniLM-L6-v2",
            cache_folder="c:/Users/Anand/Desktop/video-rag/hf_cache"
        )

        vector_store = QdrantVectorStore(
            client=self.client,
            collection_name="video-rag"
        )

        storage_context = StorageContext.from_defaults(
            vector_store=vector_store
        )

        self.index = VectorStoreIndex.from_vector_store(
            vector_store=vector_store,
            embed_model=self.embed_model
        )

    def get_retriever(self):

        return self.index.as_retriever(
            similarity_top_k=5
        )
