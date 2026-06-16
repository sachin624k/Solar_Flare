def assess_risk(
        flare_class
):

    """
    Convert solar flare class
    into operational warning level
    """

    if flare_class.startswith("A"):

        return {

            "risk_level":
                "MINIMAL 🟢",

            "recommendation":
                "Normal solar background. No action required."

        }

    elif flare_class.startswith("B"):

        return {

            "risk_level":
                "LOW 🟢",

            "recommendation":
                "Weak solar activity. Continue monitoring."

        }

    elif flare_class.startswith("C"):

        return {

            "risk_level":
                "WATCH 🟡",

            "recommendation":
                "Minor flare detected. Monitor satellites and communication systems."

        }

    elif flare_class.startswith("M"):

        return {

            "risk_level":
                "WARNING 🟠",

            "recommendation":
                "Strong flare. Satellite operators should prepare protective actions."

        }

    elif flare_class.startswith("X"):

        return {

            "risk_level":
                "CRITICAL 🔴",

            "recommendation":
                "Extreme solar event. Satellite safe mode and communication precautions recommended."

        }

    else:

        return {

            "risk_level":
                "UNKNOWN",

            "recommendation":
                "Unable to classify solar condition."

        }

# testing
if __name__ == "__main__":

    result = assess_risk(
        "M-Class"
    )

    print(
        result
    )