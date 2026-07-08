from pathlib import Path

from app.generation.llm_service import LLMService
from app.animation.hyperframes_prompt import HYPERFRAMES_PROMPT


class HyperFramesGenerator:

    def __init__(self):

        self.llm = LLMService()

        self.output_file = Path(
            r"C:\Users\Anand\Desktop\hyperframes-project\my-video\index.html"
        )

    def generate(self, heygen_script, storyboard=None):

        if storyboard is None:
            user_prompt = heygen_script
        else:
            user_prompt = f"""
NARRATION
========================

{heygen_script}


STORYBOARD
========================

{storyboard}
"""

        html = self.llm.generate(

            user_prompt=user_prompt,

            system_prompt=HYPERFRAMES_PROMPT

        )

        if html.strip().startswith("```"):
            lines = html.strip().splitlines()
            if lines[0].startswith("```"):
                lines = lines[1:]
            if lines and lines[-1].startswith("```"):
                lines = lines[:-1]
            html = "\n".join(lines).strip()

        self.output_file.write_text(
            html,
            encoding="utf-8"
        )

        return self.output_file
