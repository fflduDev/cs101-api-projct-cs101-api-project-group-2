import requests
from file_utils import log_activity, read_log, clear_log

EARTHQUAKE_URL = "https://earthquake.usgs.gov/fdsnws/event/1/query"

OPTIONS = [
    "Show total number of earthquakes",
    "List all earthquake locations/titles",
    "Search earthquakes by keyword",
    "Filter earthquakes by magnitude or alert",
    "Show strongest/weakest earthquake",
    "View activity log",
    "Clear activity log",
]


def get_data():
    """Request earthquake data and return it as a Python dictionary."""
    params = {
        "format": "geojson",
        "minmagnitude": 6,
        "limit": 5,
    }
    response = requests.get(EARTHQUAKE_URL, params=params)
    data = response.json()
    return data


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
    """Prompt the user until they enter a valid menu number, logging invalid entries."""
    while True:
        raw = input(f"Enter choice (0-{len(OPTIONS)}): ").strip()
        if raw.isdigit():
            choice = int(raw)
            if 0 <= choice <= len(OPTIONS):
                return choice
        log_activity("Invalid choice: " + raw)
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
    keyword = input("Enter keyword to search: ").strip()
    log_activity("Searched earthquakes for: " + keyword)
    print(f"[stub] Will search earthquakes for keyword: {keyword}")


def filter_items(response):
    # Owner: Carly
    print("[stub] Will filter earthquakes by category/magnitude.")


def show_extremes(response):
    # Owner: Carly
    print("[stub] Will show strongest/weakest earthquake.")


def main():
    data = get_data()
    log_activity("Program started")

    while True:
        show_menu()
        choice = get_choice()

        if choice == 0:
            if confirm_quit():
                log_activity("Program ended")
                print("Goodbye!")
                break
            else:
                log_activity("Cancelled quit")
        elif choice == 1:
            log_activity("Option 1: Show total number of earthquakes")
            show_count(data)
            pause()
        elif choice == 2:
            log_activity("Option 2: List all earthquake locations/titles")
            list_all(data)
            pause()
        elif choice == 3:
            log_activity("Option 3: Search earthquakes by keyword")
            search_items(data)
            pause()
        elif choice == 4:
            log_activity("Option 4: Filter earthquakes by magnitude or alert")
            filter_items(data)
            pause()
        elif choice == 5:
            log_activity("Option 5: Show strongest/weakest earthquake")
            show_extremes(data)
            pause()
        elif choice == 6:
            log_activity("Viewed the log")
            print("\n--- Activity Log ---")
            print(read_log())
            pause()
        elif choice == 7:
            clear_log()
            log_activity("Cleared the log")
            print("Log cleared.")
            pause()


if __name__ == "__main__":
    main()