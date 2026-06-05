from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from langchain_core.utils.uuid import uuid7
from src.agents.agent import agent

router = APIRouter()


class ChatRequest(BaseModel):
    question: str

@router.get("/")
def home():
    return {"message": "API is running"}

@router.post("/chat")
def chat(request: ChatRequest):
    config = {"configurable": {"thread_id": str(uuid7())}}

    result = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": request.question
                }
            ]
        },
        config=config,
    )

    answer = result["messages"][-1].content
    return{"answer": answer}
