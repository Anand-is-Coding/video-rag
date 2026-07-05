import cv2
from pathlib import Path


class FrameExtractor:

    def __init__(self, interval_seconds=5):
        self.interval = interval_seconds

    def extract(
        self,
        video_path,
        output_folder="frames"
    ):

        output_folder = Path(output_folder)
        output_folder.mkdir(exist_ok=True)

        video = cv2.VideoCapture(video_path)

        fps = video.get(cv2.CAP_PROP_FPS)

        frame_interval = int(fps * self.interval)

        frame_number = 0

        frames = []

        while True:

            success, frame = video.read()

            if not success:
                break

            if frame_number % frame_interval == 0:

                timestamp = frame_number / fps

                filename = output_folder / f"frame_{len(frames)}.jpg"

                cv2.imwrite(str(filename), frame)

                frames.append({

                    "frame": filename.name,

                    "timestamp": round(timestamp,2),

                    "path": str(filename)

                })

            frame_number += 1

        video.release()

        return frames
