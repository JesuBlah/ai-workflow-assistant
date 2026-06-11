from fastapi import APIRouter
from model import ask

router = APIRouter()

@router.get("/chat")
def chat(question: str):

    answer = ask(question)

    return {
        "question": question,
        "answer": answer
    }