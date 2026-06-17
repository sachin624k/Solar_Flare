from astropy.io import fits

import pandas as pd
import numpy as np
import os

ADITYA_FILE = (
    "data/raw/aditya_l1/"
    "solexs/"
    "AL1_SLX_L1_20260614_v1.0/"
    "SDD2/"
    "AL1_SOLEXS_20260614_SDD2_L1.lc.gz"
)

OUTPUT_FILE = (
    "data/processed/"
    "aditya_solexs.csv"
)

def process_solexs():

    print(
        "Processing Aditya-L1 SoLEXS data..."
    )

    hdul = fits.open(
        ADITYA_FILE
    )

    data = hdul[
        "RATE"
    ].data

    # Convert FITS big-endian format
    # into normal numpy format
    time_data = np.array(
        data["TIME"],
        dtype=np.float64
    )

    counts_data = np.array(
        data["COUNTS"],
        dtype=np.float64
    )

    df = pd.DataFrame(
        {
            "time": time_data,

            "solexs_counts": counts_data,

            "source": "ISRO_ADITYA_L1",

            "instrument": "SoLEXS",
        }
    )

    # remove invalid measurements
    df = df.dropna()

    df = df.reset_index(
        drop=True
    )

    os.makedirs(
        "data/processed",
        exist_ok=True
    )

    df.to_csv(
        OUTPUT_FILE,
        index=False
    )

    hdul.close()

    print(
        "Saved:",
        OUTPUT_FILE
    )

    print(
        df.head()
    )


if __name__ == "__main__":

    process_solexs()