from app.animation.animation_planner import AnimationPlanner
from app.animation.composition_generator import CompositionGenerator

planner = AnimationPlanner()

generator = CompositionGenerator()

transcript = """
Today we are going to understand Ohm's Law.

Voltage is directly proportional to current.

The mathematical formula is V equals I R.
"""

plan = planner.generate(transcript)

# MVP Debug Mode
plan = [plan[0]]

scene_files = generator.generate_all_scenes(plan)

index_file = generator.generate_index(plan)

print()

print("Master Composition:")

print(index_file)
