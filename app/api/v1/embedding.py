from fastapi import APIRouter

from app.services.embedding_service import (
    EmbeddingService
)

router = APIRouter()

embedding_service = EmbeddingService()


@router.get("/embedding")
def get_embedding():

    sample_text = (
        "Employees receive 12 casual leaves annually."
    )

    embedding = (
        embedding_service.generate_embedding(
            sample_text
        )
    )

    return {
        "vector_length": len(embedding),
        "first_5_values": embedding[:5]
    }