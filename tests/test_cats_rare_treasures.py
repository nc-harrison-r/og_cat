'''This module contains the test suite for the
`Cat's Rare Treasures` FastAPI app.'''
import pytest
from db.seed import seed_db
from fastapi.testclient import TestClient
from main import app

@pytest.fixture(autouse=True)
def reset_db():
    seed_db('test')

@pytest.mark.it("200: GET /api/shops")
def test_get_treasures():
    client = TestClient(app)
    response = client.get("/api/shops")
    assert response.status_code == 200
    shops = response.json()
    assert len(shops) == 11
    for shop in shops:
        assert isinstance(shop["shop_id"], int)
        assert isinstance(shop["shop_name"], str)
        assert isinstance(shop["slogan"], str)
