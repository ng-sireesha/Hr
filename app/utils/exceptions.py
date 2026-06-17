from fastapi import HTTPException


class LLMServiceException(
    Exception
):
    pass