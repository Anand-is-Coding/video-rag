import json

from app.animation.prompts import (
    ANIMATION_SYSTEM_PROMPT,
    build_animation_prompt
)

from app.generation.llm_service import LLMService


class AnimationPlanner:

    def __init__(self):

        self.llm = LLMService()

    def generate(
        self,
        transcript: str
    ):

        user_prompt = build_animation_prompt(
            transcript
        )

        response = self.llm.generate(
            user_prompt=user_prompt,
            system_prompt=ANIMATION_SYSTEM_PROMPT
        )

        # Remove markdown fences if Gemini returns them
        response = response.strip()

        if response.startswith("```json"):
            response = response.replace("```json", "", 1)

        if response.startswith("```"):
            response = response.replace("```", "", 1)

        if response.endswith("```"):
            response = response[:-3]

        response = response.strip()

        return json.loads(response)
