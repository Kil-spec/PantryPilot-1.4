import sqlite3
import pytest

from pantrypilot.repository.db import get_connection, init_db
from pantrypilot.repository.item_repository import ItemRepository
from pantrypilot.services.item_service import ItemService

@pytest.fixture
def db_connection():
    connection = get_connection(":memomry:")
    init_db(connection)

    yield connection

    connection.close()

@pytest.fixture 
def item_repo(db_connection: sqlite3.Connection):
    return ItemRepository(db_connection)

@pytest.fixture
def item_service(item_repo: ItemRepository):
    return ItemService(item_repo)