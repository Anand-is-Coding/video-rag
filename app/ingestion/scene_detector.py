from pathlib import Path
import cv2

from scenedetect import open_video
from scenedetect import SceneManager
from scenedetect.detectors import ContentDetector


class SceneDetector:

    def __init__(
        self,
        output_folder="frames",
        frame_interval=20
    ):

        self.output_folder = Path(output_folder)

        self.output_folder.mkdir(
            parents=True,
            exist_ok=True
        )

        self.frame_interval = frame_interval

    def _save_frame(
        self,
        capture,
        second,
        output_path
    ):

        fps = capture.get(cv2.CAP_PROP_FPS)

        frame_number = int(second * fps)

        capture.set(
            cv2.CAP_PROP_POS_FRAMES,
            frame_number
        )

        success, frame = capture.read()

        if success:

            cv2.imwrite(
                str(output_path),
                frame
            )

            return True

        return False

    def _are_similar(
        self,
        image1_path,
        image2_path,
        threshold=5
    ):

        image1 = cv2.imread(str(image1_path))
        image2 = cv2.imread(str(image2_path))

        if image1 is None or image2 is None:
            return False

        image1 = cv2.resize(image1, (320, 180))
        image2 = cv2.resize(image2, (320, 180))

        difference = cv2.absdiff(
            image1,
            image2
        )

        gray = cv2.cvtColor(
            difference,
            cv2.COLOR_BGR2GRAY
        )

        mean_difference = gray.mean()

        return mean_difference < threshold

    def detect(self, video_path):

        for f in self.output_folder.glob("*.jpg"):
            f.unlink(missing_ok=True)

        video = open_video(str(video_path))

        scene_manager = SceneManager()

        scene_manager.add_detector(
            ContentDetector(
                threshold=27.0
            )
        )

        scene_manager.detect_scenes(video)

        scene_list = scene_manager.get_scene_list()

        capture = cv2.VideoCapture(
            str(video_path)
        )

        results = []

        for scene_number, scene in enumerate(scene_list, start=1):

            start = max(0, scene[0].get_seconds())

            end = scene[1].get_seconds()

            current = start

            while current < end:

                image_name = (
                    f"scene_{scene_number}_"
                    f"{int(current)}.jpg"
                )

                image_path = (
                    self.output_folder /
                    image_name
                )

                saved = self._save_frame(
                    capture,
                    current,
                    image_path
                )

                if not saved:

                    current += self.frame_interval

                    continue

                if len(results) > 0:

                    previous_frame = results[-1]["path"]

                    if self._are_similar(
                        previous_frame,
                        image_path
                    ):

                        image_path.unlink(
                            missing_ok=True
                        )

                        current += self.frame_interval

                        continue

                results.append(
                    {
                        "scene": scene_number,
                        "frame": image_path.name,
                        "timestamp": round(current, 2),
                        "path": str(image_path)
                    }
                )

                current += self.frame_interval

        capture.release()

        return results
