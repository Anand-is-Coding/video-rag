from pathlib import Path

import faiss

from llama_index.core import (
    StorageContext,
    VectorStoreIndex
)

from llama_index.embeddings.huggingface import (
    HuggingFaceEmbedding
)

from llama_index.vector_stores.faiss import (
    FaissVectorStore
)

from app.rag.llama_index_builder import LlamaDocumentLoader
from app.rag.node_parser import NodeParser


class IndexBuilder:

    def __init__(self):

        self.embed_model = HuggingFaceEmbedding(

            model_name="sentence-transformers/all-MiniLM-L6-v2",

            cache_folder="c:/Users/Anand/Desktop/video-rag/hf_cache"

        )

        self.loader = LlamaDocumentLoader()

        self.node_parser = NodeParser()

    def build(self, nodes):

        dimension = 384

        faiss_index = faiss.IndexFlatL2(dimension)

        vector_store = FaissVectorStore(

            faiss_index=faiss_index

        )

        storage_context = StorageContext.from_defaults(

            vector_store=vector_store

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

        # Step 3 - Build Vector Index
        index = self.build(nodes)

        # Step 4 - Save Index
        self.save(

            index,

            persist_dir=persist_dir

        )

        return index
