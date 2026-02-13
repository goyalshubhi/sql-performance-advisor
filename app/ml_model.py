import joblib
from sklearn.ensemble import RandomForestRegressor

MODEL_FILE = "cost_model.pkl"

def train_model(X, y):
    model = RandomForestRegressor(n_estimators=50, random_state=42)
    model.fit(X, y)
    joblib.dump(model, MODEL_FILE)


def predict_cost(X):
    model = joblib.load(MODEL_FILE)
    return model.predict(X)

