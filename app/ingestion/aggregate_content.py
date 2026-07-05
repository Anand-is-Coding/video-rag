import json
from pathlib import Path


class ContentAggregator:

    def aggregate(
        self,
        merged_file,
        output_folder="processed"
    ):

        output_folder = Path(output_folder)
        output_folder.mkdir(exist_ok=True)

        merged_file = Path(merged_file)

        with open(
            merged_file,
            "r",
            encoding="utf-8"
        ) as f:
            merged_data = json.load(f)

        aggregated = []

        current_block = None

        current_text = []

        current_slide = ""

        current_section = ""

        current_start = None

        current_end = None
