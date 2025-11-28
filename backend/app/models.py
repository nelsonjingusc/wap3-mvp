from pydantic import BaseModel, Field
from typing import Optional, Literal


class EscrowIntent(BaseModel):
    user_id: str = Field(..., description="End user or agent identifier")
    goal: str = Field(..., description="Natural language description of what the user wants")
    asset_symbol: str = Field(..., description="Symbol of the asset that will be transferred")
    amount: float = Field(..., gt=0, description="Requested transfer amount")
    risk_level: Literal["low", "medium", "high"] = Field(
        "low", description="Risk preference that influences guardrails"
    )
    max_slippage_bps: int = Field(
        50, description="Maximum acceptable slippage in basis points"
    )
    deadline_seconds: int = Field(
        300, description="Soft deadline for this intent in seconds"
    )


class ExecutionPlan(BaseModel):
    plan_id: str
    normalized_asset: str
    normalized_amount: float
    risk_level: str
    max_slippage_bps: int
    deadline_seconds: int
    steps: list[str]


class SettlementRequest(BaseModel):
    plan_id: str
    dry_run: bool = False


class SettlementResult(BaseModel):
    plan_id: str
    success: bool
    simulated_tx_id: Optional[str]
    receipt_id: str
    message: str
