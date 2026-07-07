from pathlib import Path


class AssetMapper:

    def __init__(self):

        self.assets = {

            "lightning.svg": [

                "lightning",

                "electricity",

                "bolt",

                "energy"

            ],

            "battery.svg": [

                "battery",

                "cell",

                "electric cell",

                "power source",

                "dc source"

            ],

            "circuit.svg": [

                "circuit",

                "electrical circuit",

                "wiring",

                "connection"

            ],

            "graph.svg": [

                "graph",

                "chart",

                "plot"

            ],

            "book.svg": [

                "book",

                "education",

                "learning"

            ]

        }

        self.asset_folder = Path(
            r"C:\Users\Anand\Desktop\hyperframes-project\my-video\assets\icons"
        )

    def find(self, description):

        if not description:

            return None

        description = str(description).lower()

        for asset, aliases in self.assets.items():

            for alias in aliases:

                if alias in description:

                    return self.asset_folder / asset

        return None
