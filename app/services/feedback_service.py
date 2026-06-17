from app.database import SessionLocal
from app.api.v1.feedback import Feedback


class FeedbackService:

    @staticmethod
    def save_feedback(
        message_id: int,
        rating: int
    ):

        db = SessionLocal()

        try:

            feedback = Feedback(
                message_id=message_id,
                rating=rating
            )

            db.add(feedback)
            db.commit()

        finally:
            db.close()