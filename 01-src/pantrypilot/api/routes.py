from typing import List
from fastapi import APIRouter, Depends, status

from pantrypilot.api.dependencies import get_item_service
from pantrypilot.api.schemes import ItemCreate, ItemResponse
from pantrypilot.services.item_service import ItemService
from pantrypilot.domain.expiry_policy import classify_risk

router = APIRouter(prefix="/items", tags=["Inventory"])

def _to_response(item, risk=None) -> ItemResponse:
    risk = risk if risk is not None else classify_risk(item.expiry_date)
    return ItemResponse(
        id=item.id,
        name=item.name,
        category=item.category,
        quantity=item.quantity,
        unit=item.unit,
        expiry_date=item.expiry_date,
        risk_level=risk,
    )

@router.post("/", response_model=ItemResponse, status_code=status.HTTP_201_CREATED)
def create_item(payload: ItemCreate, item_ser: ItemService = Depends(get_item_service)):
    item = item_ser.create_item(
        name=payload.name,
        category=payload.category, 
        quantity=payload.quantity,
        unit=payload.unit,
        expiry_date=payload.expiry_date)

    return _to_response(item)
    
@router.get("/", response_model=List[ItemResponse])
def list_items(item_ser: ItemService = Depends(get_item_service)):
    return [_to_response(item) for item in item_ser.get_all_items()]


@router.get("/expiring-soon", response_model=List[ItemResponse])
def list_expiring_soon(item_ser: ItemService = Depends(get_item_service)):
    expiring = item_ser.get_items_expiring_soon()
    return [_to_response(item, risk) for item, risk in expiring]

@router.get("/{item_id}", response_model=ItemResponse)
def get_item(item_id: int, item_ser: ItemService = Depends(get_item_service)):
    item = item_ser.get_item(item_id)
    return _to_response(item)

@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int, item_ser: ItemService = Depends(get_item_service)):
    item_ser.delete_item(item_id)