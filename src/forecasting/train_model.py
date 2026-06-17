import pandas as pd
import joblib
import os
import numpy as np

from sklearn.model_selection import train_test_split

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score
)

from xgboost import XGBClassifier

DATA_PATH = (
    "data/processed/"
    "ml_dataset.csv"
)

MODEL_PATH = (
    "models/"
    "flare_forecaster.pkl"
)

def train_model():
    print(
        "Training Solar Flare Forecast Model..."
    )

    # load dataset
    df = pd.read_csv(
        DATA_PATH
    )

    # remove infinity values
    df = df.replace(
        [np.inf, -np.inf],
        np.nan
    )

    # remove invalid rows
    df = df.dropna()

    features = [
        "soft_mean_30",
        "soft_max_30",
        "soft_variance_30",
        "soft_hard_ratio",
        "flux_change"
    ]

    X = df[
        features
    ]

    y = df[
        "flare_next_30min"
    ]

    # split train/test
    X_train, X_test, y_train, y_test = (
        train_test_split(
            X,
            y,
            test_size=0.2,
            random_state=42,
            stratify=y
        )
    )

    model = XGBClassifier(
        n_estimators=300,
        learning_rate=0.05,
        max_depth=5,
        eval_metric="logloss"
    )

    model.fit(
        X_train,
        y_train
    )

    predictions = model.predict(
        X_test
    )

    print(
        "\nMODEL PERFORMANCE"
    )

    print(
        "Accuracy:",
        accuracy_score(
            y_test,
            predictions
        )
    )

    print(
        "Precision:",
        precision_score(
            y_test,
            predictions
        )
    )

    print(
        "Recall:",
        recall_score(
            y_test,
            predictions
        )
    )

    os.makedirs(
        "models",
        exist_ok=True
    )

    joblib.dump(
        model,
        MODEL_PATH
    )

    print(
        "\nModel saved:",
        MODEL_PATH
    )

if __name__ == "__main__":

    train_model()