import pytest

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

def test_expiry_policy():
    pass