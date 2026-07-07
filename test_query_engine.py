import sys
sys.stdout.reconfigure(encoding='utf-8')

from app.rag.query_engine import QueryEngine

engine = QueryEngine()

try:
    question = input("Ask a question: ")
except EOFError:
    question = "Why do we need LangChain?"
    print(f"Ask a question: {question}")

print()

print("=" * 60)

answer = engine.query(question)

print(answer)
