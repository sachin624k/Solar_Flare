from astropy.io import fits

ADITYA_FILE = (
    "data/raw/aditya_l1/"
    "solexs/"
    "AL1_SLX_L1_20260614_v1.0/"
    "SDD2/"
    "AL1_SOLEXS_20260614_SDD2_L1.lc.gz"
)

def read_aditya_file():

    print(
        "Reading Aditya-L1 SoLEXS Data..."
    )

    hdul = fits.open(
        ADITYA_FILE
    )

    print(
        "\nColumns:"
    )
    
    for hdu in hdul:
        if hasattr(
            hdu,
            "columns"
        ):
            
            print(
                hdu.columns
            )

    print(
        hdul.info()
    )

    print(
        "\nAvailable Data:"
    )

    for index, hdu in enumerate(hdul):

        print(
            index,
            hdu.name
        )

    print(
        "\nAditya-L1 file loaded successfully!"
    )

    hdul.close()

if __name__ == "__main__":

    read_aditya_file()