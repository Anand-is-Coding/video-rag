import subprocess
from pathlib import Path


class VideoMerger:

    def __init__(self):
        self.output_file = Path(
            r"C:\Users\Anand\Desktop\hyperframes-project\my-video\final_video.mp4"
        )

    def merge(self, mp4_files, output_path=None):
        if output_path is not None:
            self.output_file = Path(output_path)

        if not mp4_files:
            return None

        # Ensure parent folder exists
        self.output_file.parent.mkdir(parents=True, exist_ok=True)

        list_file = self.output_file.parent / "concat_list.txt"
        lines = []
        for p in mp4_files:
            abs_path = Path(p).resolve().as_posix()
            lines.append(f"file '{abs_path}'")

        list_file.write_text("\n".join(lines), encoding="utf-8")

        cmd = [
            "ffmpeg",
            "-y",
            "-f", "concat",
            "-safe", "0",
            "-i", str(list_file),
            "-c", "copy",
            str(self.output_file)
        ]

        subprocess.run(cmd, check=True)

        # Clean up temporary concat list file
        if list_file.exists():
            list_file.unlink()

        return self.output_file
