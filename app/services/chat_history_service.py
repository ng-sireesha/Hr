from app.database import SessionLocal
from app.models.chat_history import ChatHistory


class ChatHistoryService:

    @staticmethod
    def save_message(
        role: str,
        content: str
    ):

        db = SessionLocal()

        try:

            message = ChatHistory(
                role=role,
                content=content
            )

            db.add(message)
            db.commit()
            db.refresh(message)

            return message.id

        finally:
            db.close()

    @staticmethod
    def get_history():

        db = SessionLocal()

        try:

            messages = (
                db.query(ChatHistory)
                .order_by(ChatHistory.id)
                .all()
            )

            return [
                {
                    "role": msg.role,
                    "content": msg.content
                }
                for msg in messages
            ]

        finally:
            db.close()