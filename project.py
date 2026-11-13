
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


def show_menu():
    print("menu test")

def main():
    if __name__ == "__main__":
        main()

def search_by_keyword(response):
    # Assigned to: [Carly]
    print("[stub] Search by keyword - not implemented yet.")

import json
import requests

API_URL = "https://your-api-url-here"  # Keep your Checkpoint 1 URL

OPTIONS = [
    "Show total number of items",
    "List all names/titles",
    "Search by keyword",
    "Filter by category",
    "Show highest/lowest stat",
]

def show_menu():
    """Display the main menu banner and numbered options."""
    print("\n" + "=" * 40)
    print("       YOUR PROJECT TITLE MENU")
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
    # Owner: [Ava]
    print("[stub] Will show total count of items.")


def list_all(response):
    # Owner: [Ava]
    print("[stub] Will list all names/titles.")


def search_items(response):
    # Owner: [Carly]
    print("[stub] Will search items by keyword.")


def filter_items(response):
    # Owner: [Carly]
    print("[stub] Will filter items by category.")


def show_extremes(response):
    # Owner: [Carly]
    print("[stub] Will show highest/lowest stat.")


def main():
    response = get_data()  # Your existing Checkpoint 1 fetch function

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