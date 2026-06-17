class PromptBuilder:

    @staticmethod
    def build_prompt(
        question: str,
        context_chunks: list,
        history: list
    ):

        context = "\n".join(
            context_chunks
        )

        conversation = ""

        for msg in history:

            conversation += (
                f"{msg['role']}: "
                f"{msg['content']}\n"
            )

        prompt = f"""
You are an HR assistant.

Use only the provided context.

Previous Conversation:
{conversation}

Context:
{context}

Question:
{question}

Answer:
"""

        return prompt