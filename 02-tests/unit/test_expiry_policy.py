import pytest
from datetime import date, timedelta
from pantrypilot.domain.expiry_policy import classify_risk, RiskLevel

def test_classify_risk_none():
    assert classify_risk(None) == RiskLevel.UNKNOWN

@pytest.mark.parametrize(
    "days_offset, expected_risk",
    [
        (-1, RiskLevel.EXPIRED),
        (0, RiskLevel.CRITICAL),
        (2, RiskLevel.CRITICAL),
        (3, RiskLevel.WARNING),
        (5, RiskLevel.WARNING),
        (6, RiskLevel.SAFE),
    ],
)

def test_classify_risk_w_parameters(days_offset: int, expected_risk: RiskLevel):
    reference_date = date(2026, 8, 1)
    expiry_date = reference_date + timedelta(days=days_offset)

    result = classify_risk(expiry_date, reference_date=reference_date)
    assert result == expected_risk
