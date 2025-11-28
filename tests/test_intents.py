import pytest
from backend.app.models import EscrowIntent
from backend.app.services.intent_compiler import compile_intent


def test_compile_intent_basic():
    """Test basic intent compilation"""
    intent = EscrowIntent(
        user_id="test_user",
        goal="Test goal",
        asset_symbol="btc",
        amount=1.5,
        risk_level="low",
    )

    plan = compile_intent(intent)

    assert plan.normalized_asset == "BTC"
    assert plan.normalized_amount == 1.5
    assert plan.risk_level == "low"
    assert len(plan.steps) > 0
    assert plan.plan_id.startswith("plan_")


def test_compile_intent_normalization():
    """Test that asset symbols are normalized to uppercase"""
    intent = EscrowIntent(
        user_id="test_user",
        goal="Test goal",
        asset_symbol="eth",
        amount=10.123456789,
        risk_level="medium",
    )

    plan = compile_intent(intent)

    assert plan.normalized_asset == "ETH"
    assert plan.normalized_amount == 10.123457  # Rounded to 6 decimals


def test_compile_intent_with_custom_params():
    """Test intent compilation with custom slippage and deadline"""
    intent = EscrowIntent(
        user_id="test_user",
        goal="Test goal",
        asset_symbol="sui",
        amount=100.0,
        risk_level="high",
        max_slippage_bps=100,
        deadline_seconds=600,
    )

    plan = compile_intent(intent)

    assert plan.max_slippage_bps == 100
    assert plan.deadline_seconds == 600
    assert plan.risk_level == "high"
