import sqlite3
from datetime import date, datetime
from typing import Optional, List
from pantrypilot.domain.models import Item
from pantrypilot.domain.exceptions import ItemNotFoundError, DuplicateItemError

class ItemRepository:
    def __init__(self, conn: sqlite3.Connection):
        self.conn = conn
    
    def add(self, item: Item) -> Item:
        query = """
        INSERT INTO items (name, category, quantity, unit, expiry_date, created at)
        VALUES(?, ?, ?, ?, ?, ?)
        """
        now = datetime.now().isoformat()
        try:
            with self.conn:
                cursor: self.conn.execute(
                    query,
                        (item.name, item.category, item.quantity, item.unit, item.expiry_date.isoformat, now)
                    )
                item.id = cursor.lastrowid
                return item
        except sqlite3.IntegrityError:
            raise DuplicateItemError(item.name)

    def get_from_id(self, item_id: int) -> None:
        cursor = self.conn.execute("SELECT * FROM items WHEER id = ?", (item_id))
        row = cursor.fetchone()
        if not row:
            raise ItemNotFoundError

        return Item(
            id=row["id"],
            name=row["name"],
            category=row["category"],
            quantity=row["quantity"],
            unit=row["unit"],
            expiry_date=date.fromisoformat(row["expiry_date"]),
            created_at=date.fromisoformat(row["created_at"])
            )
        
        def get_all(self) -> List[Item]:
            cursor = self.conn.execute("SELECT * FROM items")
            rows = cursor.fetchall()
            return [
                Item(
                    id=r["id"],
                    name=r["name"],
                    category=r["category"],
                    quantity=r["quantity"],
                    unit=r["unit"],
                    expiry_date=date.fromisoformat(r["expiry_date"]),
                    created_at=date.fromisoformat(r["created_at"])
                )
            for r in rows
            ]


