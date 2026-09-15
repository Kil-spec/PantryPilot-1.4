from dataclasses import dataclass
from datetime import date, datetime
from typing import Optional

@dataclass
class Item:
    name: str
    category: str
    quantity: int
    unit: str
    id: Optional[int] = None
    expiry_date: Optional[date] = None
    created_at: Optional[datetime] = None