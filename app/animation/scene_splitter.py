import re
from pathlib import Path


class SceneSplitter:

    def split(self, heygen_script):
        if hasattr(heygen_script, "read_text"):
            text = heygen_script.read_text(encoding="utf-8")
        elif isinstance(heygen_script, str) and (len(heygen_script) < 500) and (heygen_script.endswith(".txt") or "/" in heygen_script or "\\" in heygen_script):
            p = Path(heygen_script)
            if p.exists() and p.is_file():
                text = p.read_text(encoding="utf-8")
            else:
                text = heygen_script
        else:
            text = str(heygen_script)

        # Split text into paragraphs first
        paragraphs = [p.strip() for p in text.splitlines() if p.strip()]
        
        # Split paragraphs into sentences/clauses while keeping delimiters (like periods and <break time="..."/>) attached
        sentences = []
        for p in paragraphs:
            # We split on whitespace following either:
            # 1) a break tag closing />
            # 2) a sentence punctuation [.!?।"'।] NOT immediately followed by whitespace and a <break tag
            parts = re.split(r'(?:(?<=/>)|(?<=[.!?।"\'।])(?!\s*<break))\s+', p)
            for part in parts:
                if part.strip():
                    sentences.append(part.strip())

        raw_scenes = []
        current_scene = []
        current_words = 0

        for sent in sentences:
            sent_words = len(sent.split())
            # Target scene block size: approximately 180-220 words
            if current_words >= 180:
                raw_scenes.append(" ".join(current_scene).strip())
                current_scene = [sent]
                current_words = sent_words
            elif current_words + sent_words > 220 and current_words >= 150:
                raw_scenes.append(" ".join(current_scene).strip())
                current_scene = [sent]
                current_words = sent_words
            else:
                current_scene.append(sent)
                current_words += sent_words

        if current_scene:
            raw_scenes.append(" ".join(current_scene).strip())

        scenes = []
        for idx, text in enumerate(raw_scenes, start=1):
            wc = len(text.split())
            scenes.append({
                "scene_number": idx,
                "word_count": wc,
                "estimated_duration": round(wc / 8),
                "text": text
            })

        return scenes
