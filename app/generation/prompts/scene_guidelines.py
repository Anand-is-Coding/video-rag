SCENE_GUIDELINES = """
====================================================
VISUAL DESIGN
====================================================

1. Use the Cyber-Chalkboard theme only.
2. Use premium gradients throughout the scene.
3. Use glassmorphism panels with subtle blur.
4. Use soft glow effects on important elements.
5. Add subtle animated background particles for depth.
6. Maintain a modern premium educational aesthetic.
7. Keep visual consistency across all scenes.
8. Use icons and illustrations that match the educational topic.
9. Use high contrast for readability.
10. Avoid unnecessary decorative elements.

====================================================
LAYOUT
====================================================

1. The output resolution must always be 1920 × 1080 (16:9).
2. Reserve a 620px wide center corridor for the AI avatar.
3. Never place important content inside the avatar corridor.
4. Place educational content only in the left and right columns.
5. Maintain balanced spacing between all visual elements.
6. Keep enough whitespace to avoid visual clutter.
7. Display one primary concept per scene.
8. Use a clear visual hierarchy (Title → Subtitle → Content).
9. Align elements consistently using a grid-based layout.
10. Prevent any overlap between text, icons, diagrams, and equations.

====================================================
TYPOGRAPHY
====================================================

1. Use Outfit as the primary font.
2. Keep all on-screen text in English only.
3. Use a clear typography hierarchy:
   - Title
   - Subtitle
   - Supporting Text
4. Keep text concise and easy to read.
5. Use large font sizes suitable for 1920×1080 resolution.
6. Maintain high contrast between text and background.
7. Highlight important keywords using color, weight, or glow.
8. Avoid long paragraphs on screen.
9. Maintain consistent font sizes throughout the video.
10. Ensure all text remains readable throughout animations.

====================================================
ANIMATION
====================================================

1. Use GSAP for all animations.
2. Use smooth spring-like easing for object motion.
3. Use fade-in and fade-out transitions to avoid flash frames.
4. Animate objects sequentially based on narration timing.
5. Keep all animations smooth and cinematic.
6. Use subtle scale and position animations where appropriate.
7. Avoid sudden or distracting movements.
8. Keep animation speed natural and easy to follow.
9. Synchronize all animations with the narration timeline.
10. Maintain a consistent 25 FPS animation timing.
11. Animate only meaningful elements; avoid unnecessary motion.
12. Ensure transitions between scenes are seamless.
13. Keep animations deterministic for the same input.
14. Use smooth entrance and exit animations for every scene.
15. Ensure the final frame of one scene transitions cleanly into the next.

====================================================
QUALITY
====================================================

1. Produce a premium educational video suitable for professional online learning.
2. Maintain a clean, modern, and visually balanced design.
3. Ensure every scene communicates one clear concept.
4. Avoid visual clutter and unnecessary elements.
5. Use diagrams, icons, and illustrations instead of long text whenever possible.
6. Keep all content aligned and evenly spaced.
7. Ensure no text, icons, or diagrams overlap.
8. Maintain visual consistency across all scenes.
9. Generate reusable and modular HTML components.
10. Ensure the generated HTML, CSS, and JavaScript are valid and error-free.
11. Return only valid HyperFrames HTML without explanations, Markdown, or JSON.
12. Ensure all assets, animations, and timelines are fully renderable by HyperFrames.
13. Optimize the scene for readability, accessibility, and cinematic presentation.
14. Every generated scene should look like a premium educational animation rather than a presentation slide.
15. Prioritize clarity, simplicity, and educational effectiveness over excessive visual effects.
"""
