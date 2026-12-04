from datetime import datetime

LOG_FILE = "activity_log.txt"


def log_activity(message):
    """Add one line to the end of the log, with the date and time."""
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a") as f:
        f.write(stamp + " | " + str(message) + "\n")


def read_log():
    """Return the whole log, or a message if there is none yet."""
    try:
        with open(LOG_FILE, "r") as f:
            return f.read()
    except FileNotFoundError:
        return "No activity yet."


def clear_log():
    """Erase the log. Write mode replaces everything in the file."""
    with open(LOG_FILE, "w") as f:
        f.write("")