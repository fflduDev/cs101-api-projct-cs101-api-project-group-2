import requests

PEOPLE_URL = "https://swapi.dev/api/people/" # Star Wars characters

def get_raw_data():
  """Request the characters and return them as Python data."""
  response = requests.get(PEOPLE_URL)
  print("Status:", response.status_code)
  return response.json()
