import pandas as pd
import os

INPUT_FILE = (
    "data/processed/"
    "goes_aditya_format.csv"
)

OUTPUT_FILE = (
    "data/processed/"
    "solar_features.csv"
)

def create_features():

    print(
        "Creating solar AI features..."
    )

    df = pd.read_csv(
        INPUT_FILE
    )

    df["timestamp"] = pd.to_datetime(
        df["timestamp"]
    )

    df = df.sort_values(
        "timestamp"
    )

    # 30 minute average flux
    df["soft_mean_30"] = (

        df["soft_xray_flux"]
        .rolling(30)
        .mean()

    )

    # Maximum recent activity
    df["soft_max_30"] = (

        df["soft_xray_flux"]
        .rolling(30)
        .max()

    )

    # Solar instability
    df["soft_variance_30"] = (

        df["soft_xray_flux"]
        .rolling(30)
        .std()

    )

    # Soft / Hard X-ray ratio
    df["soft_hard_ratio"] = (

        df["soft_xray_flux"]
        /
        df["hard_xray_flux"]

    )

    # Rise speed
    df["flux_change"] = (

        df["soft_xray_flux"]
        .pct_change()

    )

    # remove first empty rows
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
        "Features saved:",
        OUTPUT_FILE
    )

    print(
        df.head()
    )

    return df

if __name__ == "__main__":

    create_features()