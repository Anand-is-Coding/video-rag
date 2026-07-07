from app.generation.llm_service import LLMService
from app.generation.prompts import (
    HEYGEN_SYSTEM_PROMPT,
    build_heygen_prompt
)


class HeyGenGenerator:

    def __init__(self):

        self.llm = LLMService()

    def generate(
        self,
        transcript: str
    ):

        user_prompt = build_heygen_prompt(
            transcript
        )

        script = self.llm.generate(

            user_prompt=user_prompt,

            system_prompt=HEYGEN_SYSTEM_PROMPT

        )

        return script
