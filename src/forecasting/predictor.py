import pandas as pd
import joblib

MODEL_PATH = (
    "models/"
    "flare_forecaster.pkl"
)

DATA_PATH = (
    "data/processed/"
    "solar_features.csv"
)

def predict_flare():
    print(
        "Running AI Solar Forecast..."
    )

    # load trained model
    model = joblib.load(
        MODEL_PATH
    )

    # load latest features
    df = pd.read_csv(
        DATA_PATH
    )
    latest = df.iloc[-1]
    features = [
        "soft_mean_30",
        "soft_max_30",
        "soft_variance_30",
        "soft_hard_ratio",
        "flux_change"
    ]
    X_latest = (
        latest[features]
        .to_frame()
        .T
    )

    # convert values for XGBoost
    X_latest = X_latest.astype(
        float
    )

    # probability of flare
    probability = (
        model
        .predict_proba(
            X_latest
        )[0][1]
    )
    if probability >= 0.7:
        forecast = (
            "HIGH FLARE POSSIBILITY 🚨"
        )
    elif probability >= 0.4:
        forecast = (
            "MODERATE SOLAR ACTIVITY ⚠️"
        )
    else:
        forecast = (
            "LOW FLARE POSSIBILITY 🟢"
        )

    result = {
        "flare_probability":
            round(
                probability * 100,
                2
            ),
        "forecast":
            forecast
    }
    return result

if __name__ == "__main__":
    output = predict_flare()
    print(
        output
    )