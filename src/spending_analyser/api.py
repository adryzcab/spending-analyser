from typing import Optional

import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel
from sklearn.pipeline import Pipeline

from spending_analyser.categoriser import categorise
from spending_analyser.model import suggest_categories


class Transaction(BaseModel):
    description: str
    amount: float


class CategoryResult(BaseModel):
    category: str
    source: str
    confidence: Optional[float] = None


def create_app(model: Pipeline) -> FastAPI:
    """Build the categorisation API around a trained model."""
    app = FastAPI(title="Spending Analyser")

    @app.get("/health")
    def health() -> dict:
        return {"status": "ok"}

    @app.post("/categorise")
    def categorise_transaction(transaction: Transaction) -> CategoryResult:
        category = categorise(transaction.description, transaction.amount)
        if category != "Other":
            return CategoryResult(category=category, source="rule")

        suggestion = suggest_categories(model, pd.Series([transaction.description])).iloc[0]
        return CategoryResult(
            category=suggestion["suggestion"],
            source="model",
            confidence=float(suggestion["confidence"]),
        )

    return app