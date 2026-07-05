from pathlib import Path
from faster_whisper import WhisperModel
import json


class VideoTranscriber:
    def __init__(
        self,
        model_size="base",
        device="cpu",
        compute_type="int8"
    ):
        self.model = WhisperModel(
            model_size,
            device=device,
            compute_type=compute_type
        )

    def transcribe(self, audio_path, output_dir="transcripts"):

        audio_path = Path(audio_path)

        output_dir = Path(output_dir)
        output_dir.mkdir(exist_ok=True)

        transcript_file = output_dir / f"{audio_path.stem}.json"

        segments, info = self.model.transcribe(
            str(audio_path),
            beam_size=5
        )

        print("=" * 60)
        print("Detected Language :", info.language)
        print("Language Probability :", info.language_probability)
        print("=" * 60)

        transcript = []

        for segment in segments:

            transcript.append({

                "start": round(segment.start, 2),

                "end": round(segment.end, 2),

                "text": segment.text.strip()

            })

        with open(transcript_file, "w", encoding="utf-8") as f:

            json.dump(
                transcript,
                f,
                indent=4,
                ensure_ascii=False
            )

        return transcript_file
