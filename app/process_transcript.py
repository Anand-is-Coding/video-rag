import json
from pathlib import Path


class TranscriptProcessor:
    def __init__(self, output_dir="processed"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def process(self, transcript_path, source_name=None, source_type="video"):
        transcript_path = Path(transcript_path)

        if not transcript_path.exists():
            raise FileNotFoundError(f"Transcript file not found: {transcript_path}")

        # Derive source_name if not explicitly provided
        if not source_name:
            source_name = f"{transcript_path.stem}.mp4"

        with open(transcript_path, "r", encoding="utf-8") as f:
            raw_segments = json.load(f)

        processed_segments = []
        segment_id = 1

        for seg in raw_segments:
            cleaned_text = seg.get("text", "").strip()

            # Skip empty segments
            if not cleaned_text:
                continue

            start = round(float(seg.get("start", 0.0)), 2)
            end = round(float(seg.get("end", 0.0)), 2)
            duration = round(end - start, 2)

            processed_segments.append({
                "segment_id": segment_id,
                "source_type": source_type,
                "source_name": source_name,
                "start": start,
                "end": end,
                "duration": duration,
                "text": cleaned_text
            })
            segment_id += 1

        output_file = self.output_dir / transcript_path.name

        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(processed_segments, f, indent=4, ensure_ascii=False)

        return output_file


if __name__ == "__main__":
    processor = TranscriptProcessor()
    sample_path = Path("transcripts/sample.json")
    if sample_path.exists():
        out_path = processor.process(sample_path, source_name="sample.mp4")
        print(f"Transcript processed successfully -> {out_path}")
    else:
        print(f"Error: {sample_path} not found.")
