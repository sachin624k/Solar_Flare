import pandas as pd

DATA_FILE = (
    "data/processed/"
    "goes_aditya_format.csv"
)

def get_data_metadata():
    df = pd.read_csv(
        DATA_FILE
    )
    latest_time = (
        pd.to_datetime(
            df["timestamp"]
        )
        .max()
    )

    metadata = {
        "primary_source":

            "NOAA GOES",

        "satellite":

            "GOES-18",

        "instrument":

            "X-Ray Sensor (XRS)",

        "measurement":

            "Solar X-Ray Flux",

        "cadence":

            "1 Minute",

        "latest_observation":
            str(
                latest_time
            ),

        "total_samples":
            len(
                df
            ),

        "pipeline":

            "NOAA Satellite → SolarGuard Processing → AI Forecast Engine",

        "verification":

            "Operational space weather observation data"
    }
    return metadata

if __name__ == "__main__":
    print(
        get_data_metadata()
    )