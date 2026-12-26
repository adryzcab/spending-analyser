from spending_analyser.api import create_app
from spending_analyser.model import load_model

app = create_app(load_model("models/deployable.joblib"))