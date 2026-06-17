from app.services.app_state import (
    knowledge_base
)


class RetrievalService:

    def retrieve(
        self,
        question: str
    ):

        return knowledge_base.search(
            question
        )