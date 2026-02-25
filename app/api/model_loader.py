import joblib
from app.core.config import MODEL_PATH

def load_model():
    try:
        model = joblib.load(MODEL_PATH)
        return model
    except Exception as e:
        raise RuntimeError(f"Failed to load model: {e}")