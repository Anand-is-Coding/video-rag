from pathlib import Path
from app.animation.hyperframes_generator import HyperFramesGenerator


class MultiSceneGenerator:

    def __init__(self):
        self.base_dir = Path(r"C:\Users\Anand\Desktop\hyperframes-project\my-video")

    def generate(self, scenes):
        hf = HyperFramesGenerator()
        created_files = []

        for scene in scenes:
            scene_num = scene["scene_number"]
            scene_dir = self.base_dir / f"scene_{scene_num:03d}"
            scene_dir.mkdir(parents=True, exist_ok=True)

            # Point output_file to the specific scene folder without modifying HyperFramesGenerator class
            output_path = scene_dir / "index.html"
            hf.output_file = output_path

            try:
                hf.generate(scene["text"], storyboard=scene.get("storyboard"))
            except Exception as e:
                print(f"[MultiSceneGenerator] Warning: HTML generation failed for Scene {scene_num}: {e}. Using fallback.")
                # Fallback valid HTML template when LLM free tier quota (20 req/day) is exhausted
                duration = scene.get("estimated_duration", 20)
                fallback_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Scene {scene_num} - Quota Fallback</title>
</head>
<body style="background:#060913; color:#fff; font-family:Outfit, sans-serif;">
    <div id="root" data-composition-id="root" data-width="1920" data-height="1080" data-duration="{duration}">
        <div class="column-left" style="position:absolute; left:80px; width:520px; top:100px;">
            <h1 style="color:#00f2fe;">Scene {scene_num}</h1>
        </div>
        <div class="column-right" style="position:absolute; left:1320px; width:520px; top:100px;">
            <div class="glass-panel" style="background:rgba(15,23,42,0.4); padding:40px; border-radius:24px;">
                <p>{scene['text']}</p>
            </div>
        </div>
    </div>
</body>
</html>"""
                output_path.write_text(fallback_html, encoding="utf-8")

            created_files.append(output_path)

        return created_files
