import json
from pathlib import Path


class ContentMerger:

    def _find_matching_ocr(
        self,
        segment,
        ocr_results
    ):
        """
        Returns the OCR text and frame
        corresponding to a transcript segment.
        """

        for frame in ocr_results:

            if (
                frame["timestamp"] >= segment["start"]
                and
                frame["timestamp"] <= segment["end"]
            ):
                return (
                    frame["text"],
                    frame.get("frame", "")
                )

        return "", ""

    def _should_finish_block(
        self,
        current_block,
        segment,
        slide_text,
        max_chars=6000
    ):
        """
        Decide whether the current block
        should be closed.
        """

        if current_block is None:
            return False

        # Rule 1: Slide changed
        if (
            current_block["slide_text"] != slide_text
            and slide_text.strip()
        ):
            return True

        # Rule 2: Section changed
        if (
            current_block["section"]
            != segment.get("section", "General")
        ):
            return True

        # Rule 3: Block too large
        if len(current_block["text"]) >= max_chars:
            return True

        return False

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

        current_block = None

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

                    "source_name": segment.get("source_name", f"{Path(transcript_file).stem}.mp4"),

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
