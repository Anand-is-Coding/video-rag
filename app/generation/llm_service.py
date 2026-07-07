import os

from dotenv import load_dotenv

from langchain_core.messages import (
    HumanMessage,
    SystemMessage
)

from langchain_google_genai import (
    ChatGoogleGenerativeAI
)

load_dotenv()


class LLMService:

    def __init__(self):

        self.llm = ChatGoogleGenerativeAI(

            model="gemini-flash-latest",

            google_api_key=os.getenv("GEMINI_API_KEY"),

            temperature=0.3

        )

    def generate(

        self,

        user_prompt,

        system_prompt=None

    ):

        messages = []

        if system_prompt:

            messages.append(

                SystemMessage(

                    content=system_prompt

                )

            )

        messages.append(

            HumanMessage(

                content=user_prompt

            )

        )

        response = self.llm.invoke(

            messages

        )

        content = response.content
        if isinstance(content, list):
            text_parts = []
            for part in content:
                if isinstance(part, str):
                    text_parts.append(part)
                elif isinstance(part, dict) and "text" in part:
                    text_parts.append(part["text"])
            return "".join(text_parts)
        return str(content)
