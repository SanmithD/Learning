from fastapi import APIRouter
from app.services.agent_service import run_agent

router = APIRouter(prefix="/agent", tags=["Agent"])

@router.get("")
def agent(message: str):

    result = run_agent(message)

    return {
        "response": result
    }