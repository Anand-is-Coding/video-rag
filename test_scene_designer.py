import sys
import json
from app.animation.scene_splitter import SceneSplitter
from app.animation.scene_designer import SceneDesigner

sys.stdout.reconfigure(encoding='utf-8')

print("Step 1: Splitting script to get Scene 1 text...")
splitter = SceneSplitter()
scenes = splitter.split("outputs/heygen_script.txt")
scene_1_text = scenes[0]["text"]

print("\n--- Scene 1 Input Text ---")
print(scene_1_text)

print("\nStep 2: Generating JSON Storyboard via SceneDesigner...")
designer = SceneDesigner()
json_result = designer.design(scene_1_text)

print("\n--- Raw JSON Output from SceneDesigner ---")
print(json_result)

print("\n--- Verification Check ---")
try:
    parsed = json.loads(json_result)
    print("1. Is valid JSON? Yes!")
    print(f"2. scene_type: {parsed.get('scene_type')}")
    print(f"3. important_keywords: {parsed.get('important_keywords')}")
    print(f"4. visual_elements: {parsed.get('visual_elements')}")
    print(f"   left_panel: {parsed.get('left_panel')}")
    print(f"   right_panel: {parsed.get('right_panel')}")
except Exception as e:
    print("1. Is valid JSON? No! Error:", e)
