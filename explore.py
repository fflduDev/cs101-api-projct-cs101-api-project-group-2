
import requests

QUAKE_URL = "https://earthquake.usgs.gov/fdsnws/event/1/query"


import requests
from datetime import datetime

QUAKE_URL = "https://earthquake.usgs.gov/fdsnws/event/1/query"


def get_json(url, params=None):
    """Request any URL and return its data, or None on failure."""
    response = requests.get(url, params=params)

    if response.status_code != 200:
        print("Request failed with status", response.status_code)
        return None

    return response.json()


def fetch_earthquakes(params):
    """Get earthquake data from the USGS API."""
    return get_json(QUAKE_URL, params)


# --- Part 2: Parsing Functions ---

def get_earthquakes(data):
    """Return the list of earthquake feature dictionaries."""
    return data.get("features", [])


def get_earthquake_count(data):
    """Return the total count of earthquakes in the response."""
    return data.get("metadata", {}).get("count", 0)


def get_place(quake):
    """Return the location description string, or 'Unknown location'."""
    place = quake.get("properties", {}).get("place")
    return place if place is not None else "Unknown location"


def get_magnitude(quake):
    """Return magnitude as a float, or None if missing."""
    mag = quake.get("properties", {}).get("mag")
    if mag is not None:
        return float(mag)
    return None


def get_depth(quake):
    """Return depth in km (index 2 of coordinates), or None if unavailable."""
    coords = quake.get("geometry", {}).get("coordinates", [])
    if len(coords) >= 3 and coords[2] is not None:
        return float(coords[2])
    return None


def get_time(quake):
    """Convert millisecond timestamp to a readable date/time string."""
    ms = quake.get("properties", {}).get("time")
    if ms is not None:
        dt = datetime.fromtimestamp(ms / 1000)
        return dt.strftime("%Y-%m-%d %H:%M:%S")
    return "Unknown time"


def test_parsing(data):
    print("Total earthquakes:", get_earthquake_count(data))
    for quake in get_earthquakes(data)[:5]:
        print(
            get_time(quake), "|",
            get_place(quake), "|",
            "Mag:", get_magnitude(quake), "|",
            "Depth:", get_depth(quake), "km"
        )


def main():
    # Request 1: Get the 10 most recent earthquakes
    params1 = {
        "format": "geojson",
        "limit": 10
    }
    data1 = fetch_earthquakes(params1)

    # Request 2: Get 5 earthquakes with magnitude 4 or higher
    params2 = {
        "format": "geojson",
        "limit": 5,
        "minmagnitude": 4
    }
    data2 = fetch_earthquakes(params2)

    if data1 is not None:
        print("First request successful!")
        test_parsing(data1)

    if data2 is not None:
        print("\nSecond request successful!")
        test_parsing(data2)


if __name__ == "__main__":
    main()