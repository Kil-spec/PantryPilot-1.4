import pytest
from pantrypilot.domain.exceptions import (PantryPilotError, ItemNotFoundError, InvalidQuantityError, DuplicateItemError, )

def test_base_exception():
    error = PantryPilotError("Basis Fehler")
    assert isinstance(error, Exception)

def test_item_not_found_error():
    error = ItemNotFoundError(item_id=32)
    assert error.item_id == 32
    assert "32" in str(error)
    assert isinstance(error, PantryPilotError)

def test_invalid_quantity_error():
    error = InvalidQuantityError(quantity=-3)
    assert error.quantity == -3
    assert "-3" in str(error)
    assert isinstance(error, PantryPilotError)

def test_duplicate_item_error():
    error = DuplicateItemError(name="Milch")
    assert error.name == "Milch"
    assert "Milch" in str(error)
    assert isinstance (error, PantryPilotError)
    