import os
import requests

# NOAA GOES XRS real solar X-ray data URL
GOES_URL = (
    "https://services.swpc.noaa.gov/json/"
    "goes/primary/xrays-7-day.json"
)

def download_goes_data():
    print("Connecting to NOAA GOES server...")
    response = requests.get(GOES_URL)
    if response.status_code == 200:
        save_path = (
            "data/raw/goes/"
            "goes_xray_7day.json"
        )
        os.makedirs(
            os.path.dirname(save_path),
            exist_ok=True
        )
        with open(save_path, "w") as file:
            file.write(response.text)
        print(
            "GOES X-ray data downloaded successfully"
        )
        print(
            f"Saved at: {save_path}"
        )
    else:
        print(
            "Download failed:",
            response.status_code
        )

if __name__ == "__main__":
    download_goes_data()