from typing import List

from langchain_core.documents import Document


class ContextBuilder:

    def build(self, documents: List[Document]) -> str:

        if not documents:
            return ""

        # Sort by timeline
        documents = sorted(
            documents,
            key=lambda doc: doc.metadata.get("start", 0)
        )

        context = []

        context.append("=" * 60)
        context.append("VIDEO KNOWLEDGE")
        context.append("=" * 60)

        for index, doc in enumerate(documents, start=1):

            metadata = doc.metadata

            context.append(f"\nSECTION {index}")

            context.append("-" * 40)

            context.append(
                f"Timestamp : {metadata.get('start')} - {metadata.get('end')}"
            )

            context.append(
                f"Video : {metadata.get('source_name')}"
            )

            if metadata.get("frame"):
                context.append(
                    f"Frame : {metadata.get('frame')}"
                )

            context.append("")

            context.append(doc.page_content)

            context.append("\n")

        return "\n".join(context)
