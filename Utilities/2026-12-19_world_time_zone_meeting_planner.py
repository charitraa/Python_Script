"""
World Time Zone Meeting Planner

This script helps you find mutually convenient meeting times across different
time zones. It allows you to specify a base time in one time zone and see
what time that corresponds to in several other cities around the world, while
also highlighting whether those times fall within standard working hours (9 AM - 5 PM).

Dependencies:
- Python 3.9+ (uses standard library `zoneinfo` and `datetime`)
"""

from datetime import datetime
from zoneinfo import ZoneInfo


def print_meeting_planner(
    base_city: str, base_timezone: str, hour: int, minute: int = 0
):
    """Calculates and displays corresponding times for a given meeting time

    across a predefined list of world cities, marking standard working hours.
    """
    try:
        base_tz = ZoneInfo(base_timezone)
    except Exception as e:
        print(f"Error loading timezone '{base_timezone}': {e}")
        return

    # Create a datetime object for today in the base timezone with the given hour/minute
    now_in_base = datetime.now(base_tz).replace(
        hour=hour, minute=minute, second=0, microsecond=0
    )

    # Dictionary of cities and their respective IANA timezones
    target_cities = {
        "New York (USA)": "America/New_York",
        "London (UK)": "Europe/London",
        "Paris (France)": "Europe/Paris",
        "Dubai (UAE)": "Asia/Dubai",
        "Tokyo (Japan)": "Asia/Tokyo",
        "Sydney (Australia)": "Australia/Sydney",
        "Los Angeles (USA)": "America/Los_Angeles",
    }

    print("=" * 65)
    print(f" WORLD MEETING PLANNER")
    print(f" Base Time: {now_in_base.strftime('%Y-%m-%d %H:%M')} ({base_city})")
    print("=" * 65)
    print(
        f"{'City':<25} | {'Local Time':<18} | {'Status':<15}"
    )
    print("-" * 65)

    for city, tz_string in target_cities.items():
        target_tz = ZoneInfo(tz_string)
        # Convert the base time to the target city's timezone
        local_time = now_in_base.astimezone(target_tz)

        # Check if the local time is within standard working hours (9 AM to 5 PM)
        is_working_hour = 9 <= local_time.hour < 17
        status = "Working Hours" if is_working_hour else "Outside Hours"

        time_str = local_time.strftime("%b %d, %H:%M")

        print(f"{city:<25} | {time_str:<18} | {status:<15}")

    print("=" * 65)


if __name__ == "__main__":
    # Example usage: Plan a meeting that starts at 10:00 AM in New York
    print_meeting_planner(
        base_city="New York",
        base_timezone="America/New_York",
        hour=10,
        minute=0,
    )
