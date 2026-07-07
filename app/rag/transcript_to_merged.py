from pathlib import Path
import json


class TranscriptToMergedConverter:

    def convert(
        self,
        transcript_json,
        output_file="merged.json"
    ):

        transcript_json = Path(transcript_json)

        with open(
            transcript_json,
            "r",
            encoding="utf-8"
        ) as f:
            segments = json.load(f)

        merged = []

        GROUP_SIZE = 5

        for i in range(0, len(segments), GROUP_SIZE):

            group = segments[i:i + GROUP_SIZE]

            text = " ".join(
                s["text"].strip()
                for s in group
            )

            start = group[0]["start"]
            end = group[-1]["end"]

            merged.append(
                {
                    "text": text,
                    "source_name": transcript_json.name,
                    "source_type": "transcript",
                    "start": start,
                    "end": end,
                    "duration": round(end - start, 2),
                    "speaker": "",
                    "slide_text": "",
                    "frame": "",
                    "section": ""
                }
            )

        output_file = Path(output_file)

        with open(
            output_file,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                merged,
                f,
                indent=4,
                ensure_ascii=False
            )

        return output_file
