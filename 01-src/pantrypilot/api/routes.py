from typing import List
from fastapi import APIRouter, Depends, status

from pantrypilot.api.dependencies import get_item_service
from pantrypilot.api.schemes import ItemCreate, ItemResponse
from pantrypilot.services.item_service import ItemService

router = APIRouter(prefix="/items", tags=["Inventory"])

@router.post("/", response_model=ItemResponse, status_code=status.HTTP_201_CREATED)
def create_item(payload: ItemCreate, item_ser: ItemService = Depends(get_item_service)):
    item = item_ser.create_item(
        name=payload.name,
        category=payload.category, 
        quantity=payload.quantit,
        unit=payload.unit,
        expiry_date=payload.expiry_date)

    risk = item_ser.expiry_policy(item.expiry_date)
    return ItemResponse(**item.__dict__, risk_level=risk)

@router.get("/expiring-soon", response_model=List[ItemResponse])
def list_expiring_soon(item_ser: ItemService = Depends(get_item_service)):
    expiring = item_ser.get_items_expiring_soon()
    return [
        ItemResponse(**item.__dict__, risk_level=risk)
        for item, risk in expiring
    ]

@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int, item_ser: ItemService = Depends(get_item_service)):
    item_ser.delete_item(item_id)