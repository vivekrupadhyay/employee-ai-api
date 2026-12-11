from fastapi import APIRouter
from pydantic import BaseModel

from repository.employee_repository import get_all_employees
from chains import employee_chain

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

    employees = get_all_employees()

    answer = employee_chain.invoke({
        "employee_data": employees,
        "question": request.question
    })

    return {
        "question": request.question,
        "answer": answer
    }