import sqlite3
from pathlib import Path

from spending_analyser.model import save_model, train_model
from spending_analyser.storage import load_transactions

DB_PATH = "data/spending.db"
MODEL_PATH = "models/deployable.joblib"

# Rows whose descriptions contain names, found in the review in notebook 09.
# Review new labels before each retrain and add any new ones here.
EXCLUDED_IDS = [168, 68, 3, 38, 246, 112, 92, 143, 268, 212, 255]


def main():
    conn = sqlite3.connect(DB_PATH)
    df = load_transactions(conn)
    conn.close()

    df = df[df["category"] != "Transfer"]
    df = df[~df["id"].isin(EXCLUDED_IDS)]

    model = train_model(df)
    if model is None:
        print("Not enough labels to train a model.")
        return

    Path(MODEL_PATH).parent.mkdir(exist_ok=True)
    save_model(model, MODEL_PATH)

    vocabulary = model.named_steps["countvectorizer"].vocabulary_
    print("Saved", MODEL_PATH)
    print("Categories:", ", ".join(model.classes_))
    print("Vocabulary size:", len(vocabulary))


if __name__ == "__main__":
    main()