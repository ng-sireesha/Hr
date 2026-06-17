from dotenv import load_dotenv
import os

load_dotenv()


class Config:

    AWS_REGION = os.getenv(
        "AWS_REGION",
        "us-east-1"
    )

    OLLAMA_URL = os.getenv(
        "OLLAMA_URL",
        "http://localhost:11434/api/generate"
    )

    MODEL_NAME = os.getenv(
        "MODEL_NAME",
        "llama3"
    )

    TOP_K = int(os.getenv(
        "TOP_K",
        3
    ))