from app.rag.retriever import VideoRetriever
from app.generation.llm_service import LLMService


SYSTEM_PROMPT = """
You are an expert educational assistant.

Answer ONLY from the provided context.

If the answer is not present in the context,
say:

'I could not find this information in the uploaded lecture.'

Do not make up facts.

Explain clearly and simply.
"""


class QueryEngine:

    def __init__(self):

        self.retriever = VideoRetriever()

        self.llm = LLMService()

    def query(self, question):
        nodes = self.retriever.get_retriever().retrieve(question)

        context = "\n\n".join(
            node.text for node in nodes
        )

        prompt = f"""
Context:
{context}

Question:
{question}

Answer:
"""

        try:
            answer = self.llm.generate(
                user_prompt=prompt,
                system_prompt=SYSTEM_PROMPT
            )

            return answer

        except Exception:

            fallback = []
            fallback.append(
                "\nLLM is currently unavailable.\n"
            )
            fallback.append(
                "Showing the most relevant lecture segments instead.\n"
            )

            for i, node in enumerate(nodes, start=1):

                score = getattr(node, "score", None)

                metadata = node.metadata or {}

                start = metadata.get("start", "Unknown")
                end = metadata.get("end", "Unknown")

                fallback.append(
                    f"\n{'='*60}"
                )

                fallback.append(
                    f"\nChunk {i}"
                )

                if score is not None:
                    fallback.append(
                        f"\nSimilarity Score : {score:.4f}"
                    )

                fallback.append(
                    f"\nTimestamp : {start} sec → {end} sec"
                )

                fallback.append(
                    "\nContent:\n"
                )

                fallback.append(node.text)

            return "\n".join(fallback)
