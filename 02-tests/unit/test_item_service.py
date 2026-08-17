import pytest
from datetime import date, timedelta

from pantrypilot.services.item_service import ItemService
from pantrypilot.domain.exceptions import InvalidQuantityError
from pantrypilot.domain.expiry_policy import RiskLevel

def test_create_item_invalid_quantity(item_ser: ItemService):
    item = item_ser.create_item("Milch", "Milchprodukt", 4, "Liter")
    assert item.id is not None
    assert item.name == "Milch"

def test_invalid_quantity_raises_error(item_ser: ItemService):
    with pytest.raises(InvalidQuantityError):
        item_service. create_item("Riegel", "Snack", -1, "Stück")

def test_get_by_id(item_ser: ItemService):
    item = item_ser.create_item("Kaffee", "Getränk", 2, "KG")
    fetched = item_service.get_item(item.id)
    assert fetched.name == "Kaffee"

def test_items_at_risk(item_ser: ItemService):
    today = date.today()
    item_ser.create_item("Milch", "Milchprodukt", 4, "Liter", today + timedelta(days=1))
    
    items_at_risk = item_ser.get_item_at_risk()
    assert len(items_at_risk) == 1
    item, risk = items_at_risk[0]
    assert item.name == "Milch"
    assert risk == RiskLevel.CRITICAL

def test_expired_items(item_ser: ItemService):
    today = date.today()
    item_ser.create_item("Milch", "Milchprodukt", 4, "Liter", today - timedelta(days=1))
    
    items_at_risk = item_ser.get_item_at_risk()
    assert len(items_at_risk) == 1
    item, risk = items_at_risk[0]
    assert item.name == "Milch"
    assert risk == RiskLevel.EXPIRED