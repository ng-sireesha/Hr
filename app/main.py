from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.api.v1.health import router as health_router_v1
from app.api.v1.chat import router as chat_router_v1
from app.api.v1.feedback import router as feedback_router_v1
from app.api.v1.document import router as document_router
from app.api.v1.chunk import router as chunk_router
from app.api.v1.embedding import router as embedding_router
from app.api.v1.search import router as search_router
from app.api.v1.retrieval import router as retrieval_router
from app.services.app_state import knowledge_base
from app.middleware.logging_middleware import log_requests
from app.database import Base, engine
from app.models.chat_history import ChatHistory
from app.api.v1.auth import router as auth_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Enterprise HR Knowledge Assistant"
)

@asynccontextmanager
async def lifespan(app: FastAPI):

    knowledge_base.load_pdf(
        "docs/LeavePolicy.pdf"
    )

    print("Knowledge Base Loaded")

    yield


app = FastAPI(
    title="Enterprise HR Knowledge Assistant",
    lifespan=lifespan
)


app.include_router(health_router_v1, prefix="/v1", tags=["v1-health"])
app.include_router(chat_router_v1, prefix="/v1", tags=["v1-chat"])
app.include_router(feedback_router_v1, prefix="/v1", tags=["v1-feedback"])
app.include_router(document_router, prefix="/v1", tags=["v1-documents"])
app.include_router(chunk_router, prefix="/v1", tags=["v1-chunks"])
app.include_router(embedding_router, prefix="/v1", tags=["v1-embeddings"])
app.include_router(search_router, prefix="/v1", tags=["v1-search"])
app.include_router(retrieval_router, prefix="/v1", tags=["v1-retrieval"])
app.middleware("http")(log_requests)
app.include_router(
    auth_router,
    prefix="/v1",
    tags=["Authentication"]
)