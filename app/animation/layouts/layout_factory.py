from app.animation.layouts.hero_layout import HeroLayout
from app.animation.layouts.two_column_layout import TwoColumnLayout


class LayoutFactory:

    def __init__(self):

        self.layouts = {

            "hero": HeroLayout(),

            "two_column": TwoColumnLayout()

        }

    def get(self, scene):

        layout = scene.get(
            "layout",
            "hero"
        )

        return self.layouts.get(
            layout,
            self.layouts["hero"]
        )
