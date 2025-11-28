import uuid
from ..models import EscrowIntent, ExecutionPlan


def compile_intent(intent: EscrowIntent) -> ExecutionPlan:
    """
    Very simple compiler that validates and normalizes the intent.
    In a real system this would apply richer risk rules and constraints.
    """
    plan_id = f"plan_{uuid.uuid4().hex[:12]}"

    steps = [
        "validate_user",
        "check_balance",
        "evaluate_risk",
        "prepare_escrow_instruction",
        "await_proof_and_settlement",
    ]

    return ExecutionPlan(
        plan_id=plan_id,
        normalized_asset=intent.asset_symbol.upper(),
        normalized_amount=round(intent.amount, 6),
        risk_level=intent.risk_level,
        max_slippage_bps=intent.max_slippage_bps,
        deadline_seconds=intent.deadline_seconds,
        steps=steps,
    )
