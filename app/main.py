from uuid import uuid4

from fastapi import FastAPI

from app.schemas import AssistantRequest, AssistantResponse


app = FastAPI(
    title="Enterprise AI Assistant",
    description="FDE Portfolio AI Backend",
    version="1.0.0"
)


@app.get("/health")
def health_check():
    return {
        "status": "UP",
        "service": "enterprise-ai-assistant"
    }


@app.post(
    "/api/v1/assistant/requests",
    response_model=AssistantResponse
)
def submit_request(
    request: AssistantRequest
):
    request_id = str(uuid4())

    return AssistantResponse(
        request_id=request_id,
        status="RECEIVED",
        message=f"Your question has been received: {request.question}"
    )