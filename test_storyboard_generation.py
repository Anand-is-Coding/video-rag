import sys
from pathlib import Path
from app.animation.scene_splitter import SceneSplitter
from app.animation.scene_designer import SceneDesigner
from app.animation.hyperframes_generator import HyperFramesGenerator

sys.stdout.reconfigure(encoding='utf-8')

print("Step 1: Splitting script to get Scene 1...")
splitter = SceneSplitter()
scenes = splitter.split("outputs/heygen_script.txt")
scene_1_text = scenes[0]["text"]

print("\nStep 2: Designing Scene 1 Storyboard...")
designer = SceneDesigner()
storyboard = designer.design(scene_1_text)
print("Storyboard generated successfully.")

print("\nStep 3: Generating HyperFrames HTML with Storyboard...")
generator = HyperFramesGenerator()
out_file = generator.generate(scene_1_text, storyboard=storyboard)
print(f"HTML saved to: {out_file}")

content = out_file.read_text(encoding="utf-8")
print("\n--- HTML Analysis ---")
print(f"Total HTML length: {len(content)} chars ({len(content.splitlines())} lines)")

# Check if it uses storyboard elements
print("\nChecking keywords and structure in HTML:")
for term in ["left", "right", "column", "panel", "hero", "welcome", "cell", "timer", "45"]:
    count = content.lower().count(term)
    if count > 0:
        print(f"   '{term}' mentioned {count} times")

print("\nSnippet of generated HTML body:")
body_idx = content.lower().find("<body")
print(content[body_idx:body_idx+800] if body_idx != -1 else content[:800])
