"""
World Clock Tool

A beginner-friendly command-line utility to check the current time in 
various major cities across different time zones using Python's built-in 
datetime and zoneinfo modules (Python 3.9+).
"""

from datetime import datetime
try:
    from zoneinfo import ZoneInfo
except ImportError:
    # Fallback message for older Python versions
    import sys
    sys.exit("Error: This script requires Python 3.9 or newer for zoneinfo support.")


# A dictionary mapping city names to their respective IANA time zone identifiers
WORLD_CITIES = {
    "New York": "America/New_York",
    "London": "Europe/London",
    "Paris": "Europe/Paris",
    "Tokyo": "Asia/Tokyo",
    "Sydney": "Australia/Sydney",
    "São Paulo": "America/Sao_Paulo",
    "Dubai": "Asia/Dubai",
    "Hong Kong": "Asia/Hong_Kong",
}


def get_city_time(timezone_str: str) -> datetime:
    """
    Given an IANA timezone string, return the current datetime object 
    for that specific time zone.
    """
    zone = ZoneInfo(timezone_str)
    return datetime.now(zone)


def display_world_clock() -> None:
    """
    Displays the current date and time for all predefined cities 
    in a clean, formatted table layout in the console.
    """
    print("=" * 55)
    print(f"{'WORLD CLOCK TOOL':^55}")
    print("=" * 55)
    print(f"{'City':<15} | {'Date':<12} | {'Time':<10} | {'Time Zone'}")
    print("-" * 55)

    for city, tz_string in WORLD_CITIES.items():
        # Get the current time for the specific city's timezone
        city_time = get_city_time(tz_string)
        
        # Format date and time separately for neat alignment
        date_str = city_time.strftime("%Y-%m-%d")
        time_str = city_time.strftime("%H:%M:%S")
        
        # Display the formatted row
        print(f"{city:<15} | {date_str:<12} | {time_str:<10} | {tz_string}")

    print("=" * 55)


if __name__ == "__main__":
    # Run the world clock display when the script is executed directly
    display_world_clock()
