from fastapi import APIRouter

from app.services.retrieval_service import (
    RetrievalService
)

router = APIRouter()

retrieval_service = RetrievalService()


@router.get("/retrieve")
def retrieve():

    results = (
        retrieval_service.retrieve(
            pdf_path="docs/LeavePolicy.pdf",
            question="How many leaves can I take?"
        )
    )

    return {
        "results": results
    }