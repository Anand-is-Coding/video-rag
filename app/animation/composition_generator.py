from pathlib import Path
from app.animation.style_mapper import StyleMapper
from app.animation.design_system import DesignSystem
from app.animation.components.hero_title import HeroTitleComponent
from app.animation.layouts.layout_factory import LayoutFactory


class CompositionGenerator:

    def __init__(self):

        self.hyperframes_project = Path(
            r"C:\Users\Anand\Desktop\hyperframes-project\my-video"
        )

        self.index_file = self.hyperframes_project / "index.html"

        self.scenes_folder = self.hyperframes_project / "scenes"

        self.scenes_folder.mkdir(exist_ok=True)

        self.mapper = StyleMapper()

        self.hero_title = HeroTitleComponent()

        self.layout_factory = LayoutFactory()

    def generate_scene(self, scene):

        try:
            sid = int(str(scene['scene_id']).replace('scene_', '').replace('scene', ''))
        except (ValueError, TypeError, KeyError):
            sid = 1

        filename = self.scenes_folder / f"scene_{sid:03}.html"

        html = self.build_scene_html(scene)

        with open(
            filename,
            "w",
            encoding="utf-8"
        ) as f:

            f.write(html)

        return filename

    def generate_all_scenes(self, scenes):

        generated_files = []

        for scene in scenes:

            file_path = self.generate_scene(scene)

            generated_files.append(file_path)

        return generated_files

    def build_scene_html(self, scene):

        layout = self.layout_factory.get(scene)

        layout_html = layout.render(scene)

        objects_html = ""

        try:
            scene_id = int(str(scene['scene_id']).replace('scene_', '').replace('scene', ''))
        except (ValueError, TypeError, KeyError):
            scene_id = 1

        for index, obj in enumerate(scene["objects"]):

            objects_html += self.render_object(
                obj,
                scene_id,
                index
            )

        return f"""
<!DOCTYPE html>

<html>

<head>

<meta charset="UTF-8">

<title>{scene["title"]}</title>

<style>

body {{

    margin:0;

    width:{DesignSystem.WIDTH}px;

    height:{DesignSystem.HEIGHT}px;

    overflow:hidden;

    background:{self.mapper.background(scene["background"])};

    font-family:{DesignSystem.FONT_FAMILY};

}}

.scene-title {{

    position:absolute;

    top:60px;

    width:100%;

    text-align:center;

    font-size:{DesignSystem.TITLE_SIZE};

    font-weight:bold;

}}

.text-object {{

    font-size:42px;

    margin-top:25px;

    text-align:center;

}}

.image-object {{

    font-size:36px;

    margin-top:25px;

    text-align:center;

}}

.arrow-object {{

    font-size:60px;

    margin-top:25px;

    text-align:center;

}}

.slider-object {{

    font-size:60px;

    margin-top:25px;

    text-align:center;

}}

.container {{

    display:flex;

    flex-direction:column;

    justify-content:center;

    align-items:center;

    height:100%;

}}

{layout.styles()}

</style>

<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>

</head>

<body>

<div class="container">

{layout_html}

{objects_html}

</div>

<script>

const tl = gsap.timeline();

{self.build_timeline(scene)}

</script>

</body>

</html>
"""

    def render_object(self, obj, scene_id, index):

        object_type = obj["type"].lower()

        if object_type == "text":
            return self.render_text(obj, scene_id, index)

        if object_type == "image":
            return self.render_image(obj, scene_id, index)

        if object_type == "arrow":
            return self.render_arrow(obj, scene_id, index)

        if object_type == "slider":
            return self.render_slider(obj, scene_id, index)

        return ""

    def render_text(self, obj, scene_id, index):

        return f"""
<div class="text-object scene-{scene_id}-object-{index}">
    {obj["text"]}
</div>
"""

    def render_image(self, obj, scene_id, index):

        return f"""
<div class="image-object scene-{scene_id}-object-{index}">
    🖼️ {obj["text"]}
</div>
"""

    def render_arrow(self, obj, scene_id, index):

        return f"""
<div class="arrow-object scene-{scene_id}-object-{index}">
    ➜
</div>
"""

    def render_slider(self, obj, scene_id, index):

        return f"""
<div class="slider-object scene-{scene_id}-object-{index}">
    🎚️
</div>
"""

    def build_timeline(self, scene, start_time=0):

        timeline = []

        delay = 0

        try:
            sid = int(str(scene['scene_id']).replace('scene_', '').replace('scene', ''))
        except (ValueError, TypeError, KeyError):
            sid = 1

        for i, obj in enumerate(scene["objects"]):

            animation = self.mapper.animation(
                obj["animation"]
            )

            timeline.append(

                self.build_animation(
                    sid,
                    i,
                    animation,
                    start_time + delay
                )

            )

            delay += 0.8

        return "\n".join(timeline)

    def build_scene_sequence(self, scenes):

        timeline = []

        offset = 0

        for scene in scenes:

            try:
                sid = int(str(scene['scene_id']).replace('scene_', '').replace('scene', ''))
            except (ValueError, TypeError, KeyError):
                sid = 1

            duration = scene.get("duration", 5)

            timeline.append(f"""
tl.set("#scene-{sid}", {{
    visibility:"visible"
}}, {offset});

tl.to("#scene-{sid}", {{
    opacity:1,
    duration:0.5
}}, {offset});

tl.to("#scene-{sid}", {{
    opacity:0,
    duration:0.5
}}, {offset + duration - 0.5});

tl.set("#scene-{sid}", {{
    visibility:"hidden"
}}, {offset + duration});
""")

            offset += duration

        return "\n".join(timeline)

    def build_animation(

        self,

        scene_id,

        index,

        animation,

        delay

    ):

        selector = f".scene-{scene_id}-object-{index}"

        if animation == "fadeIn":

            return f"""
tl.from("{selector}", {{
    opacity:0,
    duration:0.8
}}, {delay});
"""

        if animation == "slideUp":

            return f"""
tl.from("{selector}", {{
    opacity:0,
    y:80,
    duration:1
}}, {delay});
"""

        if animation == "grow":

            return f"""
tl.from("{selector}", {{
    scale:0,
    duration:1
}}, {delay});
"""

        if animation == "zoomIn":

            return f"""
tl.from("{selector}", {{
    scale:0.2,
    duration:1
}}, {delay});
"""

        if animation == "pulse":

            return f"""
tl.from("{selector}", {{
    scale:0.8,
    duration:0.6
}}, {delay});
"""

        return f"""
tl.from("{selector}", {{
    opacity:0,
    duration:0.8
}}, {delay});
"""

    def generate_index(self, scenes):

        scene_html = []

        timeline = []

        offset = 0

        for scene in scenes:

            layout = self.layout_factory.get(scene)

            html = layout.render(scene)

            try:
                sid = int(str(scene['scene_id']).replace('scene_', '').replace('scene', ''))
            except (ValueError, TypeError, KeyError):
                sid = 1

            scene_html.append(
                f"""
<section
    id="scene-{sid}"
    class="scene">

{html}

</section>
"""
            )

            timeline.append(

                self.build_timeline(
                    scene,
                    offset
                )

            )

            offset += scene.get("duration", 5)

        html = f"""
<!DOCTYPE html>

<html>

<head>

<meta charset="UTF-8">

<title>HyperFrames Composition</title>

<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>

<style>

body {{

margin:0;

overflow:hidden;

background:#111;

}}

.scene {{

width:1920px;
height:1080px;

display:flex;

justify-content:center;
align-items:center;

}}

{self.layout_factory.get(scenes[0]).styles()}

</style>

</head>

<body>

<div id="root" data-composition-id="root" data-duration="{offset}">

{''.join(scene_html)}

</div>

<script>

window.__timelines = window.__timelines || {{}};

const tl = gsap.timeline({{ paused: true }});

window.__timelines["root"] = tl;

{''.join(timeline)}

</script>

</body>

</html>
"""

        with open(

            self.index_file,

            "w",

            encoding="utf-8"

        ) as f:

            f.write(html)

        return self.index_file
