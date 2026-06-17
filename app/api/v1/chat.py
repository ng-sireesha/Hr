from fastapi import APIRouter, HTTPException
import time

from app.models.chat_models import ChatRequest

from app.services.retrieval_service import (
    RetrievalService
)

from app.services.prompt_builder import (
    PromptBuilder
)

from app.services.llm_service import (
    LLMService
)

from app.services.mlflow_service import (
    MLflowService
)

from app.services.chat_history_service import (
    ChatHistoryService
)
from fastapi import APIRouter, HTTPException, Depends

from app.services.jwt_service import (
    get_current_user
)

router = APIRouter()

retrieval_service = RetrievalService()


@router.post("/chat")
def chat(
    request: ChatRequest,
    current_user: str = Depends(
        get_current_user
    )
):

    # Start timer
    start_time = time.time()

    # Store user question
    ChatHistoryService.save_message(
        role="user",
        content=request.question
    )

    # Get conversation history
    history = ChatHistoryService.get_history()

    # Retrieve relevant chunks
    chunks = retrieval_service.retrieve(
        request.question
    )

    # Build prompt
    prompt = PromptBuilder.build_prompt(
        question=request.question,
        context_chunks=chunks,
        history=history
    )

    try:
        # Generate answer
        answer = LLMService.generate_response(
            prompt
        )

        # Store assistant response
        answer_id = ChatHistoryService.save_message(
            role="assistant",
            content=answer
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

    # Build citations
    citations = []

    for index, chunk in enumerate(chunks, start=1):
        citations.append({
            "source": f"Document Chunk {index}",
            "content": chunk[:200]
        })
    print("===== CITATIONS =====")
    print(citations)
    print("===== END CITATIONS =====")

    # Calculate latency
    latency = time.time() - start_time

    # Log to MLflow
    MLflowService.log_chat_request(
        question=request.question,
        chunk_count=len(chunks),
        latency=latency
    )

    return {
        "user": current_user,
        "question": request.question,
        "answer": answer,
        "answer_id": answer_id,
        "citations": citations,
        "retrieved_chunks": chunks,
        "chat_history": history
    }