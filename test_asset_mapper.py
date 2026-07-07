from app.animation.asset_mapper import AssetMapper

mapper = AssetMapper()

tests = [

    "Battery",

    "Electric Cell",

    "Power Source",

    "Lightning",

    "Circuit Diagram",

    "Graph"

]

for item in tests:

    print(item)

    print(mapper.find(item))

    print("-" * 40)
