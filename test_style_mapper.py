from app.animation.style_mapper import StyleMapper

mapper = StyleMapper()

print(
    mapper.background(
        "Soft blue gradient, clean and inviting."
    )
)

print(
    mapper.animation(
        "Fade in with a subtle bounce."
    )
)

print(
    mapper.font_family()
)
