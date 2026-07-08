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

        import time
        max_retries = 4
        response = None
        for attempt in range(max_retries):
            try:
                response = self.llm.invoke(messages)
                break
            except Exception as e:
                err_str = str(e).lower()
                if ("429" in err_str or "resource_exhausted" in err_str or "quota" in err_str) and attempt < max_retries - 1:
                    wait_sec = 15 * (attempt + 1)
                    print(f"[LLMService] Rate limit hit (429). Waiting {wait_sec}s before retry {attempt + 2}/{max_retries}...")
                    time.sleep(wait_sec)
                else:
                    raise e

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
