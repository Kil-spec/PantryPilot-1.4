from typing import Generator
import sqlite3
from fastapi import Depends

from pantrypilot.repository.db import get_connection
from pantrypilot.repository.item_repository import ItemRepository
from pantrypilot.services.item_service import ItemService

def get_db() -> Generator[sqlite3.Connection, None, None]:
    connection = get_connection("pantrypilot.db")
    try:
        yield connection
    finally:
        connection.close()

def get_item_service(connection: sqlite3.Connection = Depends(get_db)) -> ItemService:
    repo = ItemRepository(connection)
    return ItemService(repo)