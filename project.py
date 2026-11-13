
import requests

EARTHQUAKE_URL = "https://earthquake.usgs.gov/fdsnws/event/1/query"

def get_data():
    """Request earthquake data and return the response."""
    params = {
        "format": "geojson",
        "minmagnitude": 6,
        "limit": 5
    }
    return requests.get(EARTHQUAKE_URL, params=params)

def main():
    response = get_data()
    print("Status:", response.status_code)
    print(response.text)

main()


def show_menu():
    print("menu test")

def main():
    if __name__ == "__main__":
        main()