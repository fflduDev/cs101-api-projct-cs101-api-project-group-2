
import requests
import json

QUAKE_URL = "https://earthquake.usgs.gov/fdsnws/event/1/query"


def get_raw_data():
    """Request earthquake data and return it as Python data."""
    response = requests.get(QUAKE_URL, params={
        "format": "geojson",
        "limit": 10
    })
    print("Status:", response.status_code)
    return response.json()


def describe(value, label="value"):
    """Print what a piece of data is and what is inside it."""
    kind = type(value).__name__

    if isinstance(value, dict):
        print(f"{label}: dict with {len(value)} keys: {list(value.keys())}")
    elif isinstance(value, list):
        print(f"{label}: list with {len(value)} items")
    else:
        print(f"{label}: {kind} = {value}")


def pretty(value, limit=1500):
    """Print data as indented JSON."""
    text = json.dumps(value, indent=2)
    print(text[:limit])

    if len(text) > limit:
        print(f"... ({len(text) - limit} more characters)")


def peek(items, count=2):
    """Print the first few items of a list."""
    for item in items[:count]:
        pretty(item, 600)
        print("-----")


def outline(value, indent=0, max_depth=4):
    """Print the shape of nested data."""
    pad = " " * indent

    if indent > max_depth:
        print(pad + "...")
    elif isinstance(value, dict):
        for key, item in value.items():
            print(f"{pad}{key}: {type(item).__name__}")

            if isinstance(item, (dict, list)):
                outline(item, indent + 1, max_depth)

    elif isinstance(value, list):
        if len(value) == 0:
            print(pad + "(empty list)")
        else:
            print(f"{pad}[0] of {len(value)}: {type(value[0]).__name__}")

            if isinstance(value[0], (dict, list)):
                outline(value[0], indent + 1, max_depth)


def explore(data):
    print(type(data))
    print(data.keys())

    earthquakes = data["features"]
    print(type(earthquakes))
    print(len(earthquakes))

    first = earthquakes[0]
    print(type(first))
    print(first.keys())

    properties = first["properties"]
    print(type(properties))
    print(properties.keys())

    print(properties["mag"])
    print(properties["place"])
    print(properties["time"])

    geometry = first["geometry"]
    print(type(geometry))
    print(geometry.keys())

    print(geometry["coordinates"])

def main():
    data = get_raw_data()
    outline(data)
    explore(data)


main()


