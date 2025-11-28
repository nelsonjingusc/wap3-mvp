from fastapi import APIRouter
from ..models import SettlementRequest, SettlementResult
from ..services.settlement_engine import execute_settlement
from ..services.proof_store import store_receipt

router = APIRouter()


@router.post("", response_model=SettlementResult)
async def settle(request: SettlementRequest) -> SettlementResult:
    """
    Execute a simulated settlement based on a validated plan.
    In a full system this would also persist a verifiable receipt.
    """
    result = execute_settlement(request)
    store_receipt(
        result.receipt_id,
        {
            "plan_id": result.plan_id,
            "success": result.success,
            "simulated_tx_id": result.simulated_tx_id,
        },
    )
    return result
