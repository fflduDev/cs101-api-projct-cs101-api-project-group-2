import requests
from datetime import datetime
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


# API REQUEST FUNCTIONS

def get_json(url, params=None):
    """Request data from a URL and return JSON."""
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        print("Request failed:", error)
        return None
    except ValueError:
        print("The response was not valid JSON.")
        return None


def get_data(params):
    """Retrieve earthquake data."""
    return get_json(EARTHQUAKE_URL, params)


# PARSING FUNCTIONS

def get_earthquakes(data):
    """Return the list of earthquakes."""
    if not isinstance(data, dict):
        return []
    return data.get("features", [])


def get_earthquake_count(data):
    """Return the number of earthquakes."""
    return len(get_earthquakes(data))


def get_place(quake):
    """Return the earthquake location."""
    properties = quake.get("properties", {})
    return properties.get("place") or "Unknown location"


def get_magnitude(quake):
    """Return the earthquake magnitude."""
    properties = quake.get("properties", {})
    magnitude = properties.get("mag")

    if magnitude is None:
        return None

    try:
        return float(magnitude)
    except (ValueError, TypeError):
        return None


def get_depth(quake):
    """Return earthquake depth in kilometers."""
    geometry = quake.get("geometry", {})
    coordinates = geometry.get("coordinates", [])

    if len(coordinates) < 3 or coordinates[2] is None:
        return None

    try:
        return float(coordinates[2])
    except (ValueError, TypeError):
        return None


def get_time(quake):
    """Convert earthquake time into a readable date."""
    properties = quake.get("properties", {})
    timestamp = properties.get("time")

    if timestamp is None:
        return "Unknown time"

    try:
        return datetime.fromtimestamp(timestamp / 1000).strftime(
            "%Y-%m-%d %I:%M %p"
        )
    except (ValueError, TypeError, OSError):
        return "Unknown time"


# LOGIC FUNCTIONS

def count_earthquakes(data):
    return get_earthquake_count(data)


def search_by_place(data, keyword):
    earthquakes = get_earthquakes(data)
    return [
        quake for quake in earthquakes
        if keyword.lower() in get_place(quake).lower()
    ]


def filter_by_magnitude(data, minimum):
    earthquakes = get_earthquakes(data)
    return [
        quake for quake in earthquakes
        if get_magnitude(quake) is not None
        and get_magnitude(quake) >= minimum
    ]


def find_biggest(data):
    earthquakes = get_earthquakes(data)
    valid = [
        quake for quake in earthquakes
        if get_magnitude(quake) is not None
    ]

    if not valid:
        return None

    return max(valid, key=get_magnitude)


def find_smallest(data):
    earthquakes = get_earthquakes(data)
    valid = [
        quake for quake in earthquakes
        if get_magnitude(quake) is not None
    ]

    if not valid:
        return None

    return min(valid, key=get_magnitude)


def average_magnitude(data):
    earthquakes = get_earthquakes(data)
    magnitudes = [
        get_magnitude(quake) for quake in earthquakes
        if get_magnitude(quake) is not None
    ]

    if not magnitudes:
        return None

    return sum(magnitudes) / len(magnitudes)


# INPUT AND FORMATTING HELPERS

def get_number(prompt):
    """Keep asking until the user enters a valid number."""
    while True:
        try:
            number = float(input(prompt))
            if number < 0:
                print("Please enter a non-negative number.")
            else:
                return number
        except ValueError:
            print("Please enter a valid number.")


def get_keyword():
    """Keep asking until the user enters a keyword."""
    while True:
        keyword = input("Enter a location keyword: ").strip()

        if keyword:
            return keyword

        print("Please enter a keyword.")


def format_earthquake(quake):
    """Format earthquake information for display."""
    place = get_place(quake)
    magnitude = get_magnitude(quake)
    depth = get_depth(quake)
    time = get_time(quake)

    if magnitude is None:
        magnitude_text = "Unknown"
    else:
        magnitude_text = str(magnitude)

    if depth is None:
        depth_text = "Unknown"
    else:
        depth_text = str(depth) + " km"

    return (
        f"{place} | Magnitude: {magnitude_text} | "
        f"Depth: {depth_text} | Time: {time}"
    )


# MENU FUNCTIONS

def show_count(data):
    # Owner: Ava
    count = count_earthquakes(data)
    print("Total earthquakes:", count)


def list_all(data):
    # Owner: Ava
    earthquakes = get_earthquakes(data)

    if not earthquakes:
        print("No earthquakes found.")
        return

    for quake in earthquakes:
        print(format_earthquake(quake))


def search_items(data):
    # Owner: Carly
    keyword = get_keyword()
    log_activity("Searched earthquakes for: " + keyword)
    matches = search_by_place(data, keyword)

    if not matches:
        print("No earthquakes found matching that keyword.")
        return

    print(len(matches), "matching earthquakes:")
    for quake in matches:
        print(format_earthquake(quake))


def filter_items(data):
    # Owner: Carly
    minimum = get_number("Enter minimum magnitude: ")
    log_activity("Filtered earthquakes by minimum magnitude: " + str(minimum))
    matches = filter_by_magnitude(data, minimum)

    if not matches:
        print("No earthquakes found at that magnitude.")
        return

    print(len(matches), "earthquakes with magnitude at least", minimum)
    for quake in matches:
        print(format_earthquake(quake))


def show_extremes(data):
    # Owner: Carly
    biggest = find_biggest(data)
    smallest = find_smallest(data)

    if biggest is None or smallest is None:
        print("No earthquakes with recorded magnitudes were found.")
        return

    print("Strongest earthquake:")
    print(format_earthquake(biggest))

    print("\nWeakest earthquake:")
    print(format_earthquake(smallest))


def show_average(data):
    # Owner: Carly
    average = average_magnitude(data)

    if average is None:
        print("No recorded magnitudes were found.")
        return

    print("Average magnitude:", round(average, 2))


# MENU SUPPORT FUNCTIONS

def show_menu():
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
    input("\nPress Enter to continue...")


def confirm_quit():
    answer = input("Are you sure you want to quit? (y/n): ").strip().lower()
    return answer in ("y", "yes")


# MAIN PROGRAM

def main():
    params = {"format": "geojson", "limit": 20}
    data = get_data(params)

    if data is None:
        print("Could not retrieve earthquake data.")
        return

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
    
  

