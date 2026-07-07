from app.animation.hyperframes_generator import HyperFramesGenerator

generator = HyperFramesGenerator()

script = """
[explaining]
Today we are going to understand Ohm's Law.

Voltage is directly proportional to current.

The formula is V = I × R.

Thank you.
"""

output = generator.generate(script)

print()

print("Generated:")

print(output)
