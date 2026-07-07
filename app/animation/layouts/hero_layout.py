from app.animation.components.hero_title import HeroTitleComponent


class HeroLayout:

    def __init__(self):

        self.hero = HeroTitleComponent()

    def render(self, scene):

        title = scene["title"]

        subtitle = scene.get(
            "visual_goal",
            ""
        )

        try:
            scene_id = int(str(scene['scene_id']).replace('scene_', '').replace('scene', ''))
        except (ValueError, TypeError, KeyError):
            scene_id = 1

        return self.hero.render(
            title,
            subtitle,
            scene_id
        )

    def styles(self):

        return self.hero.styles()
