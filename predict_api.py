from fastapi import FastAPI
import pickle
import os

app = FastAPI()

MODEL_PATH = "model.pkl"
last_modified = 0
model_bundle = None

def load_model():
    global model_bundle, last_modified
    if os.path.exists(MODEL_PATH):
        modified = os.path.getmtime(MODEL_PATH)
        if model_bundle is None or modified != last_modified:
            with open(MODEL_PATH, "rb") as f:
                model_bundle = pickle.load(f)
            last_modified = modified
            print("Model reloaded!")

@app.get("/")
def root():
    return {"message": "Iris classifier API running"}

@app.get("/predict")
def predict(sepal_length: float, sepal_width: float, petal_length: float, petal_width: float):
    load_model()
    model = model_bundle["model"]
    le = model_bundle["label_encoder"]

    X = [[sepal_length, sepal_width, petal_length, petal_width]]
    pred = model.predict(X)[0]
    species = le.inverse_transform([pred])[0]

    return {
        "input": {
            "sepal_length": sepal_length,
            "sepal_width": sepal_width,
            "petal_length": petal_length,
            "petal_width": petal_width
        },
        "predicted_species": species
    }
