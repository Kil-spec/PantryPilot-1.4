from datetime import date
from typing import List, Optional, Tuple

from pantrypilot.domain.models import Item
from pantrypilot.domain.exceptions import InvalidQuantityError
from pantrypilot.domain.expiry_policy import classify_risk, RiskLevel
from pantrypilot.repository.item_repository import ItemRepository

class ItemService:
    def __init__(self, item_repo: ItemRepository) -> None:
        self.item_repo = item_repo

    def create_item(
        self,
        name: str,
        category: str,
        quantity: int,
        unit: str,
        expiry_date: Optional[date] = None
        ) -> Item:

        if quantity <= 0:
            raise InvalidQuantityError(quantity)
        
        item = Item(
            name=name,
            category=category,
            quantity=quantity,
            unit=unit,
            expiry_date=expiry_date
        )
        return self.item_repo.add(item)
        

    def get_item(item_id: int) -> Item:
        return self.item_repo.get_from_id(item_id)

    def get_all_items(self) -> List[Item]:
        return self.item_repo.get_all()

    def update_item(self, item: Item) -> Item:
        return self.item_repo.update(item)

    def delete_item(self, item_id: int):
        return self.item_repo.delete_item(item_id)

    def get_item_at_risk() -> List[Tuple[Item, RiskLevel]]:
        items = self.item_repo.get_all()
        return [(item, classify_risk(item.expiry_date)) for item in items]

    def get_items_expiring_soon() -> List[Tuple[Item, RiskLevel]]:
        with_risk = self.item_repo.get_all()
        return [(item, risk) for item, risk in with_risk
        if risk in (RiskLevel.CRITICAL, RiskLevel.WARNING)]

    def get_expired_items() -> List[Tuple[Item, RiskLevel]]:
        with_risk = self.item_repo.get_all()
        return [(item, risk) for item, risk in with_risk if risk == RiskLevel.EXPIRED]