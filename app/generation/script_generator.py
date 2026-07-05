from app.rag.retriever import VideoRetriever

from app.generation.context_formatter import ContextFormatter

from app.generation.prompt_builder import PromptBuilder

from app.generation.llm_service import LLMService


class ScriptGenerator:

    RETRIEVAL_QUERY = (
        "Retrieve the most important concepts, definitions, explanations, "
        "and examples required to generate an educational narration script."
    )

    def __init__(self):

        self.retriever = VideoRetriever().get_retriever()

        self.context_formatter = ContextFormatter()

        self.prompt_builder = PromptBuilder()

        self.llm_service = LLMService()

    def generate(self):

        nodes = self.retriever.retrieve(self.RETRIEVAL_QUERY)

        context = self.context_formatter.format(nodes)

        prompt = self.prompt_builder.build().invoke(
            {
                "context": context
            }
        )

        response = self.llm_service.generate(
            prompt
        )

        return response
