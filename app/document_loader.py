import json
from pathlib import Path

from langchain_core.documents import Document


class VideoDocumentLoader:

    def load(self, merged_file):

        merged_file = Path(merged_file)

        with open(
            merged_file,
            "r",
            encoding="utf8"
        ) as f:

            data = json.load(f)

        documents = []

        for item in data:

            documents.append(

                Document(

                    page_content=item["text"],

                    metadata={

                        "source_name": item["source_name"],

                        "source_type": item["source_type"],

                        "start": item["start"],

                        "end": item["end"],

                        "duration": item["duration"],

                        "speaker": item["speaker"],

                        "slide_text": item["slide_text"],

                        "frame": item.get("frame", ""),

                        "section": item.get("section", "")

                    }

                )

            )

        return documents
