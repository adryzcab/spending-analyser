import pandas as pd
from fastapi.testclient import TestClient

from spending_analyser.api import create_app
from spending_analyser.model import train_model


def make_client():
    """An API around a tiny model that knows two made-up merchants."""
    rows = (
        [("ZORBLO KITCHEN", "Eating out", "manual")] * 5
        + [("KWIMPLY GROCER", "Groceries", "manual")] * 5
    )
    df = pd.DataFrame(rows, columns=["description", "category", "category_source"])
    return TestClient(create_app(train_model(df)))

def test_health_check():
    response = make_client().get("/health")
    assert response.status_code == 200

def test_rule_match_returns_rule_category():
    response = make_client().post("/categorise", json={"description": "TESCO STORES 3297", "amount": -12.5})
    assert response.status_code == 200
    body = response.json()
    assert body["category"] == "Groceries"
    assert body["source"] == "rule"
    assert body["confidence"] is None

def test_unknown_merchant_uses_model():
    response = make_client().post("/categorise", json={"description": "ZORBLO LONDON", "amount": -3.2})
    body = response.json()
    assert body["category"] == "Eating out"
    assert body["source"] == "model"
    assert 0 <= body["confidence"] <= 1

def test_wrong_field_name_is_rejected():
    response = make_client().post("/categorise", json={"desc": "BOOTS", "amount": -5.0})
    assert response.status_code == 422