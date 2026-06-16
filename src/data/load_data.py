import json
import os
import pandas as pd

RAW_PATH = "data/raw/goes/goes_xray_7day.json"
SAVE_PATH = "data/processed/goes_clean.csv"

def load_goes_data():
    print("Loading GOES X-ray data...")

    with open(RAW_PATH, "r") as file:
        data = json.load(file)

    df = pd.DataFrame(data)
    print("Raw columns:", df.columns.tolist())

    # keep important columns only
    df = df[
        [
            "time_tag",
            "satellite",
            "energy",
            "flux"
        ]
    ]

    # rename columns
    df = df.rename(
        columns={
            "time_tag": "timestamp",
            "flux": "xray_flux"
        }
    )

    # convert time text → datetime
    df["timestamp"] = pd.to_datetime(
        df["timestamp"]
    )

    # add source name
    df["source"] = "NOAA_GOES"

    # sort by time
    df = df.sort_values(
        "timestamp"
    )

    os.makedirs(
        "data/processed",
        exist_ok=True
    )

    df.to_csv(
        SAVE_PATH,
        index=False
    )

    print(
        "Clean data saved:",
        SAVE_PATH
    )

    print(
        df.head()
    )

    return df

if __name__ == "__main__":

    load_goes_data()