from datetime import date
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field

from pantrypilot.domain.expiry_policy import RiskLevel


class ItemCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=50, example="Milch")
    category: str = Field(..., min_length=1, max_length=30, example="Milchprodukt")
    quantity: int = Field(..., gt=0, example=2)
    unit: str = Field(..., min_length=1, max_length=20, examplet="Liter")
    expiry_date: Optional[date] = Field(default=None, example="2028-01-01")

class ItemResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int 
    name: str
    category: str
    quantity: int
    unit: str
    expiry_date: Optional[date] = None
    risk_level: RiskLevel = RiskLevel.UNKNOWN