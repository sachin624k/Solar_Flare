import pandas as pd
import os

INPUT_FILE = (
    "data/processed/"
    "solar_features.csv"
)

OUTPUT_FILE = (
    "data/processed/"
    "ml_dataset.csv"
)

def create_labels():

    print(
        "Creating flare prediction labels..."
    )

    df = pd.read_csv(
        INPUT_FILE
    )

    df["timestamp"] = pd.to_datetime(
        df["timestamp"]
    )

    # Future 30 minute maximum flux
    df["future_max_flux"] = (

        df["soft_xray_flux"]
        .shift(-30)
        .rolling(30)
        .max()

    )

    # Label:
    # C-Class or above flare
    # within prediction window
    df["flare_next_30min"] = (

        df["future_max_flux"]
        >=
        1e-6

    ).astype(int)

    # remove future helper column
    df = df.drop(
        columns=[
            "future_max_flux"
        ]
    )

    # remove missing rows
    df = df.dropna()

    os.makedirs(
        "data/processed",
        exist_ok=True
    )

    df.to_csv(
        OUTPUT_FILE,
        index=False
    )

    print(
        "ML dataset saved:",
        OUTPUT_FILE
    )

    print(
        df[
            "flare_next_30min"
        ].value_counts()
    )

if __name__ == "__main__":

    create_labels()