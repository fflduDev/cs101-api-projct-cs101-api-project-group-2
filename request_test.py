
import requests

PEOPLE_URL = "https://swapi.dev/api/people/"

def get_response(url, params):
    """Send a GET request and return the response."""
    return requests.get(url, params=params)

def show_response(response):
    """Print the status, content type and start of the body."""
    print("Status:", response.status_code)
    print("Content-Type:", response.headers.get("Content-Type"))
    print(response.text[:500])

def main():
    params = {"search": "sky"}
    response = get_response(PEOPLE_URL, params)
    show_response(response)

main()
