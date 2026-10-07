import pytest
from datetime import date, timedelta

@pytest.fixture
def item(client):
    def _make_item(**overrides):
        payload = {
            "name": "Milch",
            "category": "Milchprodukt",
            "quantity": 1,
            "unit": "Liter",
            "expiry_date": (date.today() + timedelta(days=1)).isoformat(),
        }
        payload.update(overrides)
        return client.post("/items/", json=payload)

    return _make_item

def test_create_item_api(item):
    res = item()
    assert res.status_code == 201
    data = res.json()
    assert data["id"] and data["name"] == "Milch" and data["risk_level"] == "Kritisch"

def test_create_dupe_item(item):
    item(name="Test", category="Test_cat")
    res = item(name="Test", category="Test_cat")

    assert res.status_code == 409
    assert "detail" in res.json()

def test_create_item_inv_q(item):
    res = item(quantity=-1)
    assert res.status_code == 422

def test_get_items(client, item):
    assert client.get("/items/").json() == []
    item(name="Test")

    res = client.get("/items/")
    assert res.status_code == 200
    assert len(res.json()) == 1

def test_delete_item(client, item):
    item_id = item().json()["id"]

    assert client.delete(f"/items/{item_id}").status_code == 204

    res = client.delete(f"/items/{item_id}")
    assert res.status_code == 404
    assert res.json()["detail"] == f"Artikel mit der ID {item_id} wurde nicht gefunden!"

