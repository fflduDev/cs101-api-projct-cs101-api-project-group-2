import requests

USGS_URL = "https://earthquake.usgs.gov/fdsnws/event/1/query"

def get_data():
    """Request earthquake data from the USGS API with query parameters."""
    params = {
        "format": "geojson",
        "minmagnitude": "6",
        "limit": 5
    }
  
    return requests.get(USGS_URL, params=params)

def main():
    """Call get_data() and print the status code and raw JSON response."""
    response = get_data()
    print("Status:", response.status_code)
    print(response.text)

main()