from fastapi import APIRouter
from app.schemas.request import AgentRequest
from app.agents.executor import execute
from fastapi import HTTPException

router = APIRouter()

@router.post("/agent")
async def run_agent(request: AgentRequest):
    try:
        return execute(request.request)
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )