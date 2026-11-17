
import requests

QUAKE_URL = "https://earthquake.usgs.gov/fdsnws/event/1/query"


def get_json(url, params=None):
    """Request any URL and return its data, or None on failure."""
    response = requests.get(url, params=params)

    if response.status_code != 200:
        print("Request failed with status", response.status_code)
        return None

    return response.json()


def get_earthquakes(params):
    """Get earthquake data from the USGS API."""
    return get_json(QUAKE_URL, params)


def main():

    # Request 1: Get the 10 most recent earthquakes
    params1 = {
        "format": "geojson",
        "limit": 10
    }

    data1 = get_earthquakes(params1)

    # Request 2: Get 5 earthquakes with magnitude 4 or higher
    params2 = {
        "format": "geojson",
        "limit": 5,
        "minmagnitude": 4
    }

    data2 = get_earthquakes(params2)

    # Display results from first request
    if data1 is not None:
        print("First request successful!")
        print("Earthquakes found:", len(data1["features"]))

    # Display results from second request
    if data2 is not None:
        print("Second request successful!")
        print("Earthquakes found:", len(data2["features"]))


if __name__ == "__main__":
    main()
