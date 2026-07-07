from pathlib import Path
import os

from dotenv import load_dotenv

from qdrant_client import QdrantClient

from llama_index.core import (
    StorageContext,
    VectorStoreIndex
)

from llama_index.embeddings.huggingface import (
    HuggingFaceEmbedding
)

from llama_index.vector_stores.qdrant import (
    QdrantVectorStore
)

from app.rag.llama_index_builder import LlamaDocumentLoader
from app.rag.node_parser import NodeParser

load_dotenv()


class IndexBuilder:

    def __init__(self):

        self.embed_model = HuggingFaceEmbedding(

            model_name="sentence-transformers/all-MiniLM-L6-v2",

            cache_folder="c:/Users/Anand/Desktop/video-rag/hf_cache"

        )

        self.loader = LlamaDocumentLoader()

        self.node_parser = NodeParser()

        self.client = QdrantClient(
            url=os.getenv("QDRANT_URL"),
            api_key=os.getenv("QDRANT_API_KEY")
        )

        self.collection_name = "video-rag"

        self.vector_store = QdrantVectorStore(
            client=self.client,
            collection_name=self.collection_name
        )

    def build(self, nodes):

        storage_context = StorageContext.from_defaults(
            vector_store=self.vector_store
        )

        index = VectorStoreIndex(
            nodes,
            storage_context=storage_context,
            embed_model=self.embed_model
        )

        return index

    def save(

        self,

        index,

        persist_dir="vector_db"

    ):

        Path(persist_dir).mkdir(

            exist_ok=True

        )

        index.storage_context.persist(

            persist_dir=persist_dir

        )

    def build_from_file(

        self,

        merged_file,

        persist_dir="vector_db"

    ):

        # Step 1 - Load merged.json
        documents = self.loader.load(merged_file)

        # Step 2 - Convert documents into nodes
        nodes = self.node_parser.parse(documents)

        print("=" * 60)
        print(f"Documents Loaded : {len(documents)}")
        print(f"Semantic Nodes   : {len(nodes)}")
        print("=" * 60)

        # Step 3 - Build Vector Index
        index = self.build(nodes)

        # Step 4 - Save Index
        self.save(

            index,

            persist_dir=persist_dir

        )

        return index
