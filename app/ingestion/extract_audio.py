from pathlib import Path
import subprocess


class AudioExtractor:
    def __init__(self, output_dir="audio"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def extract(self, video_path):
        video_path = Path(video_path)

        if not video_path.exists():
            raise FileNotFoundError(f"Video not found: {video_path}")

        output_audio = self.output_dir / f"{video_path.stem}.wav"

        command = [
            "ffmpeg",
            "-y",
            "-i",
            str(video_path),
            "-vn",
            "-acodec",
            "pcm_s16le",
            "-ar",
            "16000",
            "-ac",
            "1",
            str(output_audio)
        ]

        subprocess.run(command, check=True)

        return output_audio
