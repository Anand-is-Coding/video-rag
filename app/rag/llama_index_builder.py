import json
from pathlib import Path

from llama_index.core import Document


class LlamaDocumentLoader:

    def load(self, merged_json):

        merged_json = Path(merged_json)

        with open(
            merged_json,
            "r",
            encoding="utf-8"
        ) as f:

            data = json.load(f)

        documents = []

        current_text = ""
        current_metadata = None

        for item in data:

            document = Document(

                text=item["text"],

                metadata={

                    "source_name": item["source_name"],

                    "source_type": item["source_type"],

                    "start": item["start"],

                    "end": item["end"],

                    "duration": item["duration"],

                    "speaker": item.get("speaker", ""),

                    "slide_text": item.get("slide_text", ""),

                    "frame": item.get("frame", ""),

                    "section": item.get("section", "")

                }

            )

            documents.append(document)

        return documents
