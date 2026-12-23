import sqlite3

import pandas as pd

from spending_analyser.categoriser import CATEGORY_RULES
from spending_analyser.labelling import resolve_answer
from spending_analyser.model import suggest_categories, train_model
from spending_analyser.storage import (
    create_table,
    load_transactions,
    set_manual_category,
    transactions_to_review,
)

DB_PATH = "data/spending.db"
CATEGORIES = sorted(list(CATEGORY_RULES)) + ["Other", "Income"]

def gets_suggestions(conn: sqlite3.Connection, rows: pd.DataFrame) -> pd.DataFrame:
    """Return model suggestions for the 'Other' rows to review.
    
    Returns an empty table if there aren't enough labels to train a model,
    or if there are no 'Other' rows.
    """
    no_suggestions = pd.DataFrame(columns=["suggestion", "confidence"])

    model = train_model(load_transactions(conn))
    if model is None:
        print("Not enugh labels to train the model yet, so no suggestions this session.")
        return no_suggestions

    other = rows[rows["category"] == "Other"]
    if other.empty:
        return no_suggestions
    return suggest_categories(model, other["description"])

def main():
    conn = sqlite3.connect(DB_PATH)
    create_table(conn)
    rows = transactions_to_review(conn, sample_size=20)
    suggestions = gets_suggestions(conn, rows)

    print("Categories:", ", ".join(CATEGORIES))
    print("Enter = keep, a = accept suggestion, s = skip, q = quit\n")

    for index, row in rows.iterrows():
        line = f"{row['date']:%Y-%m-%d} {row['description']} ${row['amount']:.2f} [{row['category']}]"
        suggestion = None
        if index in suggestions.index:
            suggestion = suggestions.loc[index, "suggestion"]
            confidence = suggestions.loc[index, "confidence"]
            line += f" model: {suggestion} ({confidence:.0%})"
        print(line)

        while True:
            answer = input("> ")
            if answer == "q":
                conn.close()
                return
            if answer == "s":
                break
            category = resolve_answer(answer, row["category"], CATEGORIES, suggestion)
            if category is None:
                print("Unknown category, try again.")
                continue
            set_manual_category(conn, int(row["id"]), category)
            break

    conn.close()
    print("Done.")

if __name__ == "__main__":
    main()