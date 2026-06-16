import pandas as pd
import os

INPUT_FILE = (
    "data/processed/"
    "goes_clean.csv"
)

OUTPUT_FILE = (
    "data/processed/"
    "goes_aditya_format.csv"
)

def prepare_goes():

    print(
        "Preparing GOES data in Aditya-L1 format..."
    )

    df = pd.read_csv(
        INPUT_FILE
    )

    # convert timestamp
    df["timestamp"] = pd.to_datetime(
        df["timestamp"]
    )

    # reshape energy channels into columns
    pivot_df = df.pivot_table(
        index=[
            "timestamp",
            "satellite"
        ],
        columns="energy",
        values="xray_flux"
    ).reset_index()

    # rename GOES channels similar to Aditya instruments
    pivot_df = pivot_df.rename(
        columns={
            "0.1-0.8nm": "soft_xray_flux",
            "0.05-0.4nm": "hard_xray_flux"
        }
    )

    # add source tracking
    pivot_df["source"] = (
        "NOAA_GOES"
    )

    # arrange columns
    pivot_df = pivot_df[
        [
            "timestamp",
            "soft_xray_flux",
            "hard_xray_flux",
            "satellite",
            "source"
        ]
    ]

    os.makedirs(
        "data/processed",
        exist_ok=True
    )

    pivot_df.to_csv(
        OUTPUT_FILE,
        index=False
    )

    print(
        "Saved:",
        OUTPUT_FILE
    )

    print(
        pivot_df.head()
    )

if __name__ == "__main__":

    prepare_goes()