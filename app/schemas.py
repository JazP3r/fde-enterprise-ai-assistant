from pydantic import BaseModel, Field


class AssistantRequest(BaseModel):
    question: str = Field(
        min_length=3,
        max_length=2000,
        description="Question submitted by the user"
    )


class AssistantResponse(BaseModel):
    request_id: str
    status: str
    message: str