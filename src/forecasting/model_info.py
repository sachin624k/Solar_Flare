def get_model_info():
    return {
        "model":
            "XGBoost Classifier",
        "task":
            "30-minute Solar Flare Forecasting",
        "accuracy":
            "93.07%",
        "precision":
            "93.16%",
        "recall":
            "81.08%",
        "features":
            [
                "Soft X-Ray Flux",
                "Hard X-Ray Flux",
                "Flux Change Rate",
                "Rolling Mean",
                "Flux Variance",
                "Energy Ratio"
            ]
    }