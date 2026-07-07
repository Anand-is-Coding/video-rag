from app.generation.heygen_generator import (
    HeyGenGenerator
)

generator = HeyGenGenerator()

transcript = """
Today we are going to understand Ohm's Law.

Voltage is directly proportional to current.

The mathematical formula is V equals I R.
"""

script = generator.generate(
    transcript
)

print(script)
