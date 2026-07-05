import json
from pathlib import Path


class ContentMerger:

    def merge(
        self,
        transcript_file,
        ocr_results,
        output_folder="processed"
    ):

        output_folder = Path(output_folder)
        output_folder.mkdir(exist_ok=True)

        with open(transcript_file, "r", encoding="utf-8") as f:

            transcript = json.load(f)

        merged = []

        for segment in transcript:

            speaker = segment["text"]

            slide_text = ""
            frame_name = ""

            for frame in ocr_results:

                if (
                    frame["timestamp"] >= segment["start"]
                    and
                    frame["timestamp"] <= segment["end"]
                ):

                    slide_text = frame["text"]
                    frame_name = frame.get("frame", "")

                    break

            merged.append(

                {

                    "source_type": "video",

                    "source_name": segment.get("source_name", "sample.mp4"),

                    "section": segment.get("section", "General"),

                    "start": segment["start"],

                    "end": segment["end"],

                    "duration": segment.get("duration", round(segment["end"] - segment["start"], 2)),

                    "frame": frame_name,

                    "speaker": speaker,

                    "slide_text": slide_text,

                    "text":

                        f"Speaker:\n{speaker}\n\n"

                        f"Slide:\n{slide_text}"

                }

            )

        output = output_folder / "merged.json"

        with open(output, "w", encoding="utf8") as f:

            json.dump(

                merged,

                f,

                indent=4,

                ensure_ascii=False

            )

        return output
