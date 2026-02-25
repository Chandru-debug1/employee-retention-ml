from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent

DATA_PATH = BASE_DIR / "data" / "aug_train.csv"
MODEL_PATH = BASE_DIR / "models" / "model_v1.pkl"