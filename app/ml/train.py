import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from app.ml.pipeline import build_pipeline
from app.core.config import DATA_PATH, MODEL_PATH


def train():

    df = pd.read_csv(DATA_PATH)

    X = df.drop("target", axis=1)
    y = df["target"]

    numerical_cols = X.select_dtypes(exclude="object").columns.tolist()
    categorical_cols = X.select_dtypes(include="object").columns.tolist()

    model = build_pipeline(numerical_cols, categorical_cols)

    X_train, X_val, y_train, y_val = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42
    )

    model.fit(X_train, y_train)

    joblib.dump(model, MODEL_PATH)
    print("Model trained and saved.")


if __name__ == "__main__":
    train()