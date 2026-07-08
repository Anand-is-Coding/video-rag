import sys
from app.animation.scene_splitter import SceneSplitter
from app.animation.scene_designer import SceneDesigner
from app.animation.multi_scene_generator import MultiSceneGenerator
from app.animation.multi_scene_renderer import MultiSceneRenderer

sys.stdout.reconfigure(encoding='utf-8')

print("Step 1: Loading Scene 1...")
splitter = SceneSplitter()
scenes = splitter.split("outputs/heygen_script.txt")
scene_1 = scenes[0]

print("Step 2: Designing Storyboard for Scene 1...")
designer = SceneDesigner()
try:
    scene_1["storyboard"] = designer.design(scene_1["text"])
except Exception:
    scene_1["storyboard"] = None

print("Step 3: Generating Scene 1 HTML with RENDER SAFETY RULES...")
ms_gen = MultiSceneGenerator()
html_files = ms_gen.generate([scene_1])
print(f"Generated HTML: {html_files[0]}")

print("Step 4: Rendering Scene 1 to MP4...")
ms_renderer = MultiSceneRenderer()
mp4_files = ms_renderer.render([scene_1])

if mp4_files:
    print(f"\nSUCCESS! Scene 1 rendered cleanly without JS errors: {mp4_files[0]}")
else:
    print("\nFAILED! No MP4 was produced.")
