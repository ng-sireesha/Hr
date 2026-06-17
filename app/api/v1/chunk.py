from fastapi import APIRouter

from app.services.pdf_loader import PDFLoader
from app.services.text_chunker import TextChunker

router = APIRouter()


@router.get("/chunks")
def get_chunks():

    text = PDFLoader.load_pdf(
        "docs/LeavePolicy.pdf"
    )

    chunks = TextChunker.chunk_text(
        text=text,
        chunk_size=500
    )

    return {
        "number_of_chunks": len(chunks),
        "chunks": chunks
    }