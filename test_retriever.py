import sys
sys.stdout.reconfigure(encoding='utf-8')

from app.rag.retriever import VideoRetriever

retriever = VideoRetriever()

nodes = retriever.get_retriever().retrieve(
    "What is RAG?"
)

print("=" * 60)

print("Retrieved Nodes:", len(nodes))

print("=" * 60)

for i, node in enumerate(nodes, start=1):

    print(f"\nNode {i}")

    print("-" * 40)

    print(node.text[:500])
