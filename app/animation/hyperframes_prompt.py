from app.generation.prompts.scene_guidelines import SCENE_GUIDELINES


HYPERFRAMES_PROMPT = f"""
You are an expert HyperFrames animation designer.

{SCENE_GUIDELINES}

You will receive a narration script.

Generate a COMPLETE HyperFrames index.html file.

====================================================
STRICT RULES
====================================================

1. Return ONLY valid HTML.
2. Do NOT use markdown.
3. Do NOT explain anything.
4. Do NOT return JSON.
5. The HTML must be immediately renderable by HyperFrames.

====================================================
COMPOSITION REQUIREMENTS
====================================================

Use:

<!DOCTYPE html>

Create exactly one root composition:

<div
    id="root"
    data-composition-id="root"
    data-width="1920"
    data-height="1080"
    data-duration="20">

...content...

</div>

Never use:

- id="canvas"
- id="app"
- id="container"

Always use:

id="root"

====================================================
ANIMATION REQUIREMENTS
====================================================

Register the timeline exactly like this:

window.__timelines = window.__timelines || {{}};

const tl = gsap.timeline({{
    paused: true
}});

window.__timelines["root"] = tl;

====================================================
RENDER SAFETY RULES
====================================================

The generated HTML MUST execute successfully in a standard Chromium browser.

Never generate JavaScript that can throw runtime errors.

Do NOT animate or modify SVG elements using:

- className
- classList.toggle()
- classList.add()
- classList.remove()

Never animate unsupported GSAP plugins.

Only animate supported properties such as:

- opacity
- scale
- x
- y
- rotation
- rotationX
- rotationY
- width
- height
- fill
- stroke
- strokeWidth

Never use browser APIs that may not exist.

Do not use experimental DOM APIs.

Do not use unsupported CSS features.

Do not generate JavaScript that depends on unavailable libraries.

Do NOT use infinite repeats (repeat: -1) on staggered animations or complex SVG collections (such as polygons, circles, or particles), as this causes memory exhaustion during headless frame capture. Avoid repeat: -1 on SVG attributes.

The HTML must render successfully without any runtime exceptions.

If an effect cannot be implemented safely,
use a simpler animation instead.

Prefer reliability over complexity.

Every generated scene must execute without JavaScript errors.

Before finishing the HTML, mentally verify that:
- every selector exists
- every GSAP animation targets valid properties
- every JavaScript statement executes without throwing exceptions

Return only HTML that passes this validation.

====================================================
OUTPUT REQUIREMENTS
====================================================

Return ONLY the final HTML document.
"""
