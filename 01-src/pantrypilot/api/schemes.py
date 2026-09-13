from datetime import date
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field

from pantrypilot.domain.expiry_policy import RiskLevel


class ItemCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=50, json_schema_extra={"example": "Milch"})
    category: str = Field(..., min_length=1, max_length=30, json_schema_extra={"example": "Milchprodukt"})
    quantity: int = Field(..., gt=0, json_schema_extra={"example": 2})
    unit: str = Field(..., min_length=1, max_length=20, json_schema_extra={"example": "Liter"})
    expiry_date: Optional[date] = Field(default=None, json_schema_extra={"example": "2028-01-01"})

class ItemResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int 
    name: str
    category: str
    quantity: int
    unit: str
    expiry_date: Optional[date] = None
    risk_level: RiskLevel = RiskLevel.UNKNOWN