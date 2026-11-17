import json
import requests

EARTHQUAKE_URL = "https://earthquake.usgs.gov/fdsnws/event/1/query"

OPTIONS = [
    "Show total number of earthquakes",
    "List all earthquake locations/titles",
    "Search earthquakes by keyword",
    "Filter earthquakes by magnitude or alert",
    "Show strongest/weakest earthquake",
]


def get_data():
    """Request earthquake data and return the response."""
    params = {
        "format": "geojson",
        "minmagnitude": 6,
        "limit": 5,
    }
    return requests.get(EARTHQUAKE_URL, params=params)


def look_at_raw_data():
    """Retrieve the data and take a first look at it."""
    response = get_data()
    print("Status:", response.status_code)
    print("Characters of text:", len(response.text))
    print(response.text[:1000])

    data = response.json()
    print("The top level is a", type(data))
    if type(data) == dict:
        print("Top-level keys:", list(data.keys()))
    elif type(data) == list:
        print("Number of items:", len(data))

    print(json.dumps(data, indent=2)[:2000])


def show_menu():
    """Display the main menu banner and numbered options."""
    print("\n" + "=" * 40)
    print("         EARTHQUAKE DATA MENU")
    print("=" * 40)
    for i, option in enumerate(OPTIONS, start=1):
        print(f"{i}. {option}")
    print("0. Quit")
    print("=" * 40)


def get_choice():
    """Prompt the user until they enter a valid menu number."""
    while True:
        raw = input(f"Enter choice (0-{len(OPTIONS)}): ").strip()
        if raw.isdigit():
            choice = int(raw)
            if 0 <= choice <= len(OPTIONS):
                return choice
        print(f"Invalid input. Please enter a number between 0 and {len(OPTIONS)}.")


def pause():
    """Wait for the user to press Enter before showing the menu again."""
    input("\nPress Enter to continue...")


def confirm_quit():
    """Ask the user to confirm before exiting."""
    answer = input("Are you sure you want to quit? (y/n): ").strip().lower()
    return answer in ("y", "yes")


def show_count(response):
    # Owner: Ava
    print("[stub] Will show total count of earthquakes.")


def list_all(response):
    # Owner: Ava
    print("[stub] Will list all earthquake locations/titles.")


def search_items(response):
    # Owner: Carly
    print("[stub] Will search earthquakes by keyword.")


def filter_items(response):
    # Owner: Carly
    print("[stub] Will filter earthquakes by category/magnitude.")


def show_extremes(response):
    # Owner: Carly
    print("[stub] Will show strongest/weakest earthquake.")


def main():
    look_at_raw_data()
    response = get_data()

    while True:
        show_menu()
        choice = get_choice()

        if choice == 0:
            if confirm_quit():
                print("Goodbye!")
                break
        elif choice == 1:
            show_count(response)
            pause()
        elif choice == 2:
            list_all(response)
            pause()
        elif choice == 3:
            search_items(response)
            pause()
        elif choice == 4:
            filter_items(response)
            pause()
        elif choice == 5:
            show_extremes(response)
            pause()


main()