def classify_flare(
        soft_xray_flux
):

    """
    Classify solar flare using
    GOES X-ray classification scale

    Input:
    soft_xray_flux (W/m²)

    Output:
    A, B, C, M, X class
    """

    if soft_xray_flux < 1e-7:

        return "A-Class"

    elif soft_xray_flux < 1e-6:

        return "B-Class"

    elif soft_xray_flux < 1e-5:

        return "C-Class"

    elif soft_xray_flux < 1e-4:

        return "M-Class"

    else:

        return "X-Class"

# testing only
if __name__ == "__main__":

    test_flux = 2.5e-5

    result = classify_flare(
        test_flux
    )

    print(
        "Solar Flare:",
        result
    )