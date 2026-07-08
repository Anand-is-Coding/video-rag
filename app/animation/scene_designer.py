from app.generation.llm_service import LLMService
from app.animation.scene_designer_prompt import SCENE_DESIGNER_PROMPT


class SceneDesigner:

    def __init__(self):
        self.llm = LLMService()

    def design(self, scene_text):
        response = self.llm.generate(
            user_prompt=scene_text,
            system_prompt=SCENE_DESIGNER_PROMPT
        )

        # Clean up markdown code fences if present
        if response.strip().startswith("```"):
            lines = response.strip().splitlines()
            if lines[0].startswith("```"):
                lines = lines[1:]
            if lines and lines[-1].startswith("```"):
                lines = lines[:-1]
            response = "\n".join(lines).strip()

        return response
