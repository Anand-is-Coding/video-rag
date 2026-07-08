import sys
import os
from pathlib import Path
from app.animation.scene_splitter import SceneSplitter
from app.animation.multi_scene_generator import MultiSceneGenerator

sys.stdout.reconfigure(encoding='utf-8')

base_dir = Path(r"C:\Users\Anand\Desktop\hyperframes-project\my-video")
original_html = base_dir / "index.html"
orig_mtime = original_html.stat().st_mtime if original_html.exists() else None

print("Step 1: Splitting script into scenes...")
splitter = SceneSplitter()
scenes = splitter.split("outputs/heygen_script.txt")
print(f"Split into {len(scenes)} scenes.")

print("\nStep 2: Generating multi-scene HTMLs via MultiSceneGenerator...")
generator = MultiSceneGenerator()
created_files = generator.generate(scenes)

print("\n--- Verification Summary ---")
print(f"Total files created: {len(created_files)}")

folders = [f.parent.name for f in created_files]
print("Folders created:", ", ".join(folders))

all_have_html = all((base_dir / folder / "index.html").exists() for folder in folders)
print("Does every folder contain index.html?", "Yes" if all_have_html else "No")

new_mtime = original_html.stat().st_mtime if original_html.exists() else None
untouched = (orig_mtime == new_mtime)
print("Did original my-video/index.html remain untouched?", "Yes" if untouched else "No")

print("\nChecking sample scene content:")
for i, file_path in enumerate(created_files[:2], start=1):
    content = file_path.read_text(encoding="utf-8")
    words_in_content = len(content.split())
    print(f"Scene {i} index.html size: {words_in_content} words total")
    # Quick check if it contains text from only one scene
    print(f"Snippet from scene_{i:03d}/index.html: {content[:150].replace('/n', ' ')}...")
