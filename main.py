from src.nowcasting.detector import detect_flare

def start_solarguard():

    print(
        "\n ADITYA SOLARGUARD SYSTEM"
    )

    print(
        "AI Solar Storm Early Warning System"
    )

    print(
        "-" * 45
    )

    # run nowcasting engine
    report = detect_flare()

    print(
        "\n DATA SOURCE:"
    )

    print(
        report["source"]
    )

    print(
        "\n SOLAR STATUS:"
    )

    print(
        report["status"]
    )

    print(
        "\n FLARE CLASS:"
    )

    print(
        report["flare_class"]
    )

    print(
        "\n RISK LEVEL:"
    )

    print(
        report["risk_level"]
    )

    print(
        "\n CURRENT X-RAY FLUX:"
    )

    print(
        report["current_flux"]
    )

    print(
        "\n RATE CHANGE:"
    )

    print(
        report["rate_change"]
    )

    print(
        "\n RECOMMENDATION:"
    )

    print(
        report["recommendation"]
    )

    print(
        "\nSystem check completed..!!"
    )

if __name__ == "__main__":

    start_solarguard()