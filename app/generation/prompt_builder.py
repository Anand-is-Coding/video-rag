from langchain_core.prompts import ChatPromptTemplate


class PromptBuilder:

    def build(self):

        prompt = ChatPromptTemplate.from_messages(

            [

                (

                    "system",

                    """
You are an expert educational script writer.

Your job is to convert retrieved knowledge into a professional narration script for HeyGen.

Rules:

1. Use ONLY the provided context.

2. Never invent facts.

3. Keep the explanation educational.

4. Explain concepts clearly.

5. Preserve technical accuracy.

6. Remove unnecessary filler words.

7. Add smooth transitions between ideas.

8. Keep the narration engaging.

9. Do NOT mention timestamps.

10. Do NOT mention slides.

11. Produce narration only.

Context:

{context}
"""

                ),

                (

                    "human",

                    """
Generate the complete narration script.
"""

                )

            ]

        )

        return prompt
