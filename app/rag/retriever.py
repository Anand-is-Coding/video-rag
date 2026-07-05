from llama_index.core import load_index_from_storage
from llama_index.core import StorageContext

from llama_index.embeddings.huggingface import (
    HuggingFaceEmbedding
)

from llama_index.vector_stores.faiss import (
    FaissVectorStore
)


class VideoRetriever:

    def __init__(self):

        self.embed_model = HuggingFaceEmbedding(
            model_name="sentence-transformers/all-MiniLM-L6-v2",
            cache_folder="c:/Users/Anand/Desktop/video-rag/hf_cache"
        )

        vector_store = FaissVectorStore.from_persist_dir("vector_db")

        storage_context = StorageContext.from_defaults(
            vector_store=vector_store,
            persist_dir="vector_db"
        )

        self.index = load_index_from_storage(
            storage_context=storage_context,
            embed_model=self.embed_model
        )

    def get_retriever(self):

        return self.index.as_retriever(

            similarity_top_k=20

        )
