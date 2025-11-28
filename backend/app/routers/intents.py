from fastapi import APIRouter
from ..models import EscrowIntent, ExecutionPlan
from ..services.intent_compiler import compile_intent

router = APIRouter()


@router.post("", response_model=ExecutionPlan)
async def submit_intent(intent: EscrowIntent) -> ExecutionPlan:
    """
    Accept an EscrowIntent and return a normalized execution plan.
    This endpoint is designed for use by AI agents.
    """
    plan = compile_intent(intent)
    return plan
