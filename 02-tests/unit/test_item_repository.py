from datetime import date
import pytest

from pantrypilot.domain.exceptions import DuplicateItemError, ItemNotFoundError
from pantrypilot.domain.models import Item
from pantrypilot.repository.item_repository import ItemRepository

NON_EXISTENT_ID = 123


@pytest.fixture
def make_item():
    def _factory(name="Test", category="Test", quantity=1, unit="Stück", **kwargs):
        return Item(name=name, category=category, quantity=quantity, unit=unit, **kwargs)
    return _factory




def test_add_and_get_by_id(item_repo: ItemRepository, make_item):
    saved = item_repo.add(make_item(name="Milch", quantity=2, unit="Liter"))
    fetched = item_repo.get_by_id(saved.id)

    assert fetched.id is not None
    assert (fetched.name, fetched.quantity) == ("Milch", 2)


def test_add_duplicate_raises_exception(item_repo: ItemRepository, make_item):
    item_repo.add(make_item(name="Reis"))
    
    with pytest.raises(DuplicateItemError):
        item_repo.add(make_item(name="Reis"))


def test_get_all_sorting_nulls_last(item_repo: ItemRepository, make_item):
    item_repo.add(make_item(name="Salz", expiry_date=None))
    item_repo.add(make_item(name="Käse", expiry_date=date(2026, 8, 20)))
    item_repo.add(make_item(name="Joghurt", expiry_date=date(2026, 8, 12)))

    names = [item.name for item in item_repo.get_all()]
    assert names == ["Joghurt", "Käse", "Salz"]


def test_update_item_success(item_repo: ItemRepository, make_item):
    item = item_repo.add(make_item(name="Apfel", quantity=5))
    item.quantity = 10

    assert item_repo.update(item).quantity == 10
    assert item_repo.get_by_id(item.id).quantity == 10


def test_delete_item_success(item_repo: ItemRepository, make_item):
    item = item_repo.add(make_item())
    item_repo.delete(item.id)

    with pytest.raises(ItemNotFoundError):
        item_repo.get_by_id(item.id)


@pytest.mark.parametrize("operation", [
    lambda repo: repo.get_by_id(NON_EXISTENT_ID),
    lambda repo: repo.update(Item(id=NON_EXISTENT_ID, name="Ghost", category="X", quantity=1, unit="x")),
    lambda repo: repo.delete(NON_EXISTENT_ID),
])
def test_not_found_operations_raise_exception(item_repo: ItemRepository, operation):
    with pytest.raises(ItemNotFoundError):
        operation(item_repo)