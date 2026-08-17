import pytest
from datetime import date, timedelta

from pantrypilot.services.item_service import ItemService
from pantrypilot.domain.exceptions import InvalidQuantityError
from pantrypilot.domain.expiry_policy import RiskLevel

def test_create_item_invalid_quantity(item_ser: ItemService):
    item = item_ser.create_item("Milch", "Milchprodukt", 4, "Liter")
    assert item.id is not None
    assert item.name == "Milch"

def test_create_w_invalid_quantity():
    with pytest.raises(InvalidQuantityError):
        item_service. create_item("Riegel", "Snack", -1, "Stück")

def test_get_by_id():
    
