from llama_index.core.node_parser import SentenceSplitter


class NodeParser:

    def __init__(self):

        self.parser = SentenceSplitter(
            chunk_size=800,
            chunk_overlap=100
        )

    def parse(self, documents):

        nodes = self.parser.get_nodes_from_documents(
            documents
        )

        return nodes
