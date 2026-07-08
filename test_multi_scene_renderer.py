import sys
import os
from pathlib import Path
from app.animation.scene_splitter import SceneSplitter
from app.animation.multi_scene_renderer import MultiSceneRenderer

sys.stdout.reconfigure(encoding='utf-8')

base_dir = Path(r"C:\Users\Anand\Desktop\hyperframes-project\my-video")
orig_renders_dir = base_dir / "renders"

# Record files in original my-video/renders/ before test
orig_files_before = set(f.name for f in orig_renders_dir.glob("*.mp4")) if orig_renders_dir.exists() else set()

print("Step 1: Splitting script into scenes...")
splitter = SceneSplitter()
scenes = splitter.split("outputs/heygen_script.txt")
print(f"Loaded {len(scenes)} scenes.")

print("\nStep 2: Rendering all scenes via MultiSceneRenderer...")
renderer = MultiSceneRenderer()
rendered_mp4s = renderer.render(scenes)

print("\n--- Verification Summary ---")
print(f"1. Did all 7 scenes render successfully? {'Yes' if len(rendered_mp4s) == len(scenes) else 'No'}")
print(f"2. How many MP4 files were produced? {len(rendered_mp4s)}")

all_have_renders = True
for scene in scenes:
    s_num = scene['scene_number']
    s_dir = base_dir / f"scene_{s_num:03d}" / "renders"
    mp4s = list(s_dir.glob("*.mp4")) if s_dir.exists() else []
    if not mp4s:
        all_have_renders = False
        print(f"   Missing mp4 in scene_{s_num:03d}/renders/")
    else:
        print(f"   scene_{s_num:03d}/renders/ -> {mp4s[0].name} ({mp4s[0].stat().st_size / 1024:.1f} KB)")

print(f"3. Does each scene folder now contain renders/ with its own MP4? {'Yes' if all_have_renders else 'No'}")

orig_files_after = set(f.name for f in orig_renders_dir.glob("*.mp4")) if orig_renders_dir.exists() else set()
untouched = (orig_files_before == orig_files_after)
print(f"4. Did original my-video/renders/ remain untouched? {'Yes' if untouched else 'No'}")
if not untouched:
    print("   Added files to my-video/renders/:", orig_files_after - orig_files_before)
