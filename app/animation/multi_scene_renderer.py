from pathlib import Path
from app.animation.hyperframes_client import HyperFramesClient


class MultiSceneRenderer:

    def __init__(self):
        self.base_dir = Path(r"C:\Users\Anand\Desktop\hyperframes-project\my-video")

    def render(self, scenes):
        client = HyperFramesClient()
        rendered_files = []

        for scene in scenes:
            scene_num = scene["scene_number"]
            scene_dir = self.base_dir / f"scene_{scene_num:03d}"

            # Ensure package.json and hyperframes.json exist in scene_dir so npm executes inside scene_dir instead of climbing to base_dir
            pkg_file = scene_dir / "package.json"
            if not pkg_file.exists() and (self.base_dir / "package.json").exists():
                pkg_file.write_text((self.base_dir / "package.json").read_text(encoding="utf-8"), encoding="utf-8")

            hf_file = scene_dir / "hyperframes.json"
            if not hf_file.exists() and (self.base_dir / "hyperframes.json").exists():
                hf_file.write_text((self.base_dir / "hyperframes.json").read_text(encoding="utf-8"), encoding="utf-8")

            # Point client.project to the specific scene folder without modifying HyperFramesClient class
            client.project = scene_dir

            client.render()

            # Find the generated mp4 in scene_dir / renders /
            renders_dir = scene_dir / "renders"
            mp4_files = list(renders_dir.glob("*.mp4")) if renders_dir.exists() else []
            if mp4_files:
                # Sort by modification time to get the latest render if multiple exist
                latest_mp4 = sorted(mp4_files, key=lambda f: f.stat().st_mtime, reverse=True)[0]
                rendered_files.append(latest_mp4)

        return rendered_files
