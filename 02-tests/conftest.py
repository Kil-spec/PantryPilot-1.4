import sqlite3
import pytest
from fastapi.testclient import TestClient

from pantrypilot.repository.db import get_connection, init_db
from pantrypilot.repository.item_repository import ItemRepository
from pantrypilot.services.item_service import ItemService

from fastapi.testclient import app
from pantrypilot.main import app
from pantrypilot.api.dependencies import get_db

@pytest.fixture
def db_connection():
    connection = get_connection(":memory:")
    init_db(connection)

    yield connection

    connection.close()

@pytest.fixture 
def item_repo(db_connection: sqlite3.Connection):
    return ItemRepository(db_connection)

@pytest.fixture
def item_ser(item_repo: ItemRepository):
    return ItemService(item_repo)

@pytest.fixture
def client(db_connection):
    def _override_get_db():
        yield db_connection
    
    app.dependency_overrides[get_db] = _override_get_db

    with TestClient(app) as test_client:
        yield test_client
    
    app.dependency_overrides.clear()