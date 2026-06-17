from fastapi import APIRouter
from app.services.pdf_loader import PDFLoader

router = APIRouter()


@router.get("/document")
def read_document():

    text = PDFLoader.load_pdf(
        "docs/LeavePolicy.pdf"
    )

    return {
        "content": text
    }