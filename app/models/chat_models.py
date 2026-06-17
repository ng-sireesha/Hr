from pydantic import BaseModel


class ChatRequest(BaseModel):
    question: str


class FeedbackRequest(BaseModel):
    """Request model for feedback submission"""
    answer_id: int
    rating: int
    
    class Config:
        json_schema_extra = {
            "example": {
                "answer_id": 1,
                "rating": 5
            }
        }


class FeedbackResponse(BaseModel):
    """Response model for feedback endpoint"""
    message: str
    answer_id: int
    rating: int
    
    class Config:
        json_schema_extra = {
            "example": {
                "message": "Feedback received",
                "answer_id": 1,
                "rating": 5
            }
        }