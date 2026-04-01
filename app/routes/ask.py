from fastapi import APIRouter
from app.services.orchestrator import handle_request, handle_steps_request

router = APIRouter(prefix="/ask", tags=["Ask"])

@router.post("")
def ask(message: str, session_id: str):

    response = handle_request(message, session_id)

    return {
        "response": response
    }


@router.post("/step")
def step_fun(message: str, session_id: str):

    response = handle_steps_request(message, session_id)

    return {
        "response": response
    }