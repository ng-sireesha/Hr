from fastapi import APIRouter

from app.services.embedding_service import (
    EmbeddingService
)

from app.services.vector_store import (
    VectorStore
)

router = APIRouter()

embedding_service = EmbeddingService()


@router.get("/search")
def search_demo():

    chunks = [
        "Employees receive 12 casual leaves annually.",
        "Medical insurance is provided.",
        "Work from home is allowed twice a week."
    ]

    embeddings = []

    for chunk in chunks:

        embedding = (
            embedding_service.generate_embedding(
                chunk
            )
        )

        embeddings.append(
            embedding
        )

    vector_store = VectorStore(
        dimension=len(
            embeddings[0]
        )
    )

    vector_store.add_embeddings(
        embeddings,
        chunks
    )

    query = (
        "How many leaves can I take?"
    )

    query_embedding = (
        embedding_service.generate_embedding(
            query
        )
    )

    results = vector_store.search(
        query_embedding,
        k=2
    )

    return {
        "query": query,
        "results": results
    }