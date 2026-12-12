from fastapi import APIRouter
from pydantic import BaseModel
from fastapi.responses import StreamingResponse

from repository.employee_repository import get_all_employees
from agent import ask_agent, stream_agent

router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)


class QuestionRequest(BaseModel):
    question: str


@router.get("/")
def get_employees():
    return get_all_employees()


@router.post("/ask")
def ask_question(request: QuestionRequest):

    answer = ask_agent(request.question)

    return {
        "question": request.question,
        "answer": answer
    }


@router.post("/ask/stream")
async def ask_stream(req: QuestionRequest):
    return StreamingResponse(stream_agent(req.question), media_type="text/plain")
