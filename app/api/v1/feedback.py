from fastapi import APIRouter
from app.services.mlflow_service import MLflowService
from app.models.chat_models import FeedbackRequest, FeedbackResponse

router = APIRouter()

@router.post("/feedback", response_model=FeedbackResponse)
def feedback(request: FeedbackRequest):
    """
    Submit feedback for a chat response
    
    Args:
        request: FeedbackRequest containing answer_id and rating
    
    Returns:
        FeedbackResponse with confirmation and answer_id
    """
    MLflowService.log_feedback(
        answer_id=request.answer_id,
        rating=request.rating
    )
    
    return FeedbackResponse(
        message="Feedback received",
        answer_id=request.answer_id,
        rating=request.rating
    )
