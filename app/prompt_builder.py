class PromptBuilder:

    def build(self, context):

        return f"""
You are an expert educational content writer.

Your task is to convert the retrieved knowledge into a professional narration script for HeyGen.

Rules:

1. Use ONLY the retrieved context.
2. Do not hallucinate.
3. Keep the explanation natural.
4. Remove filler words.
5. Keep smooth transitions.
6. Preserve technical accuracy.
7. Write as if teaching students.
8. Produce narration only.

Context:

{context}
"""
