from app.services.pdf_loader import PDFLoader
from app.services.text_chunker import TextChunker
from app.services.embedding_service import EmbeddingService
from app.services.vector_store import VectorStore


class KnowledgeBase:

    def __init__(self):

        self.embedding_service = EmbeddingService()

        self.vector_store = None

        self.loaded = False

    def load_pdf(
        self,
        pdf_path: str
    ):

        text = PDFLoader.load_pdf(
            pdf_path
        )

        chunks = TextChunker.chunk_text(
            text=text,
            chunk_size=500
        )

        embeddings = []

        for chunk in chunks:

            embedding = (
                self.embedding_service
                .generate_embedding(chunk)
            )

            embeddings.append(
                embedding
            )

        self.vector_store = VectorStore(
            dimension=len(
                embeddings[0]
            )
        )

        self.vector_store.add_embeddings(
            embeddings,
            chunks
        )

        self.loaded = True

    def search(
        self,
        question: str
    ):

        question_embedding = (
            self.embedding_service
            .generate_embedding(question)
        )

        return self.vector_store.search(
            question_embedding,
            k=3
        )