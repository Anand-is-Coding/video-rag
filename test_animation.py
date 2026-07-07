from pprint import pprint

from app.animation.animation_planner import (
    AnimationPlanner
)

planner = AnimationPlanner()

transcript = """
Today we are going to understand Ohm's Law.

Voltage is directly proportional to current.

The mathematical formula is V equals I R.
"""

plan = planner.generate(transcript)

pprint(plan)
