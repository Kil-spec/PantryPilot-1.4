from dataclasses import dataclass
from datetime import date, datetime
from typing import Optional

@dataclass
class Item:
    id: Optional[int] = None
    name: str
    category: str
    quantity: int
    unit: str
    expiry_date: Optional[date] = None
    created_at: Optional[datetime] = None