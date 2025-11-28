import pytest
from backend.app.models import SettlementRequest
from backend.app.services.settlement_engine import execute_settlement


def test_settlement_execution():
    """Test basic settlement execution"""
    request = SettlementRequest(
        plan_id="plan_test123",
        dry_run=False,
    )

    result = execute_settlement(request)

    assert result.success is True
    assert result.plan_id == "plan_test123"
    assert result.simulated_tx_id is not None
    assert result.receipt_id.startswith("rcpt_")
    assert "completed" in result.message.lower()


def test_settlement_dry_run():
    """Test dry run settlement"""
    request = SettlementRequest(
        plan_id="plan_test456",
        dry_run=True,
    )

    result = execute_settlement(request)

    assert result.success is True
    assert result.plan_id == "plan_test456"
    assert result.simulated_tx_id is None
    assert result.receipt_id.startswith("rcpt_")
    assert "dry run" in result.message.lower()


def test_receipt_id_uniqueness():
    """Test that each settlement generates a unique receipt ID"""
    request1 = SettlementRequest(plan_id="plan_1", dry_run=False)
    request2 = SettlementRequest(plan_id="plan_2", dry_run=False)

    result1 = execute_settlement(request1)
    result2 = execute_settlement(request2)

    assert result1.receipt_id != result2.receipt_id
    assert result1.simulated_tx_id != result2.simulated_tx_id
