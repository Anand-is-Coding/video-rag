from llama_index.core.node_parser import (
    SentenceSplitter,
    SemanticSplitterNodeParser
)

from llama_index.embeddings.huggingface import (
    HuggingFaceEmbedding
)


class NodeParser:

    def __init__(self, mode="semantic"):

        self.mode = mode

        self.sentence_parser = SentenceSplitter(
            chunk_size=800,
            chunk_overlap=100
        )

        embed_model = HuggingFaceEmbedding(
            model_name="sentence-transformers/all-MiniLM-L6-v2",
            cache_folder="c:/Users/Anand/Desktop/video-rag/hf_cache"
        )

        self.semantic_parser = SemanticSplitterNodeParser(
            embed_model=embed_model,
            buffer_size=1,
            breakpoint_percentile_threshold=95
        )

    def parse(self, documents):

        if self.mode == "semantic":

            return self.semantic_parser.get_nodes_from_documents(
                documents
            )

        return self.sentence_parser.get_nodes_from_documents(
            documents
        )
