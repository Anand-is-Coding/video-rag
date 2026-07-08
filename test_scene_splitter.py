import sys
sys.stdout.reconfigure(encoding='utf-8')

from pathlib import Path
from app.animation.scene_splitter import SceneSplitter

splitter = SceneSplitter()

script_path = "outputs/heygen_script.txt"
scenes = splitter.split(script_path)

print(f"Total Scenes : {len(scenes)}")

for scene in scenes:
    idx = scene["scene_number"]
    words = scene["word_count"]
    duration = scene["estimated_duration"]
    preview = scene["text"][:200].replace('\n', ' ')
    print()
    print("-" * 20)
    print()
    print(f"Scene {idx}")
    print()
    print(f"({words} words | Est. Duration: {duration}s)")
    print()
    print(f"{preview}...")
