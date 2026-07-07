from app.animation.components.hero_title import HeroTitleComponent

component = HeroTitleComponent()

print(component.render(
    "Ohm's Law",
    "Understanding Electricity"
))

print(component.styles())
