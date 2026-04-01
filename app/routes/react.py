from fastapi import APIRouter
from app.services.react_agent import run_react_agent

router = APIRouter(prefix="/react", tags=["React"])

@router.get("")
def get_react_response(message: str):

    res = run_react_agent(message)

    return {
        "response": res
    }