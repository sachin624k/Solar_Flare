import pandas as pd

from src.nowcasting.flare_classifier import classify_flare
from src.nowcasting.risk_assessment import assess_risk

DATA_PATH = (
    "data/processed/"
    "goes_aditya_format.csv"
)

def detect_flare():

    print(
        "Running Smart Solar Flare Detector..."
    )

    # Load solar observations
    df = pd.read_csv(
        DATA_PATH
    )

    # make sure data is time sorted
    df = df.sort_values(
        "timestamp"
    )

    # latest X-ray value
    current_flux = (
        df.iloc[-1]
        ["soft_xray_flux"]
    )

    # value 5 minutes before
    previous_flux = (
        df.iloc[-5]
        ["soft_xray_flux"]
    )

    # calculate rate of change
    rate_change = (
        (current_flux - previous_flux)
        / previous_flux
    )

    # quiet sun background
    background_flux = (
        df
        ["soft_xray_flux"]
        .tail(60)
        .quantile(0.1)
    )

    flare_class = classify_flare(
        current_flux
    )

    risk = assess_risk(
        flare_class
    )

    # smart decision rules
    if (
        current_flux >= 1e-6
        and
        rate_change >= 0.5
    ):

        status = (
            "SOLAR FLARE ALERT 🚨"
        )

    elif (
        current_flux
        >
        background_flux * 2
    ):

        status = (
            "SOLAR ACTIVITY RISING ⚠️"
        )

    else:

        status = (
            "NORMAL ☀️"
        )

        result = {

        "status":
            status,

        "flare_class":
            flare_class,

        "risk_level":
            risk["risk_level"],

        "recommendation":
            risk["recommendation"],

        "current_flux":
            current_flux,

        "background_flux":
            background_flux,

        "rate_change":
            round(
                rate_change,
                3
            ),

        "source":
            df.iloc[-1]["source"]

    }

    return result

if __name__ == "__main__":

    output = detect_flare()

    print(
        output
    )