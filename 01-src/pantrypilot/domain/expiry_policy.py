from datetime import date, timedelta
from enum import Enum


class RiskLevel(Enum):
    SAFE = "Sicher"
    WARNING = "Warnung"
    CRITICAL = "Kritisch"
    EXPIRED = "Abgelaufen"
    UNKNOWN = "Unbekannt"

def classify_risk(expiry_date: date, reference_date: date | None = None) -> RiskLevel:

        if expiry_date is None:
            return RiskLevel.UNKNOWN

        else:
            reference_date = reference_date or date.today()
            days_left = ( expiry_date - reference_date).days 

            if days_left < 0:
                return RiskLevel.EXPIRED
            elif days_left < 3:
                return RiskLevel.CRITICAL
            elif days_left < 6:
                return RiskLevel.WARNING
            else:
                return RiskLevel.SAFE