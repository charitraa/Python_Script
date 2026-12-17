"""
World Timezone Converter

This script provides a simple and practical way to convert a given date and time 
from one timezone to another using Python's built-in datetime and zoneinfo modules.
No third-party packages are required.
"""

from datetime import datetime
from zoneinfo import ZoneInfo


def convert_timezone(dt_str, from_tz, to_tz, dt_format="%Y-%m-%d %H:%M"):
    """Converts a date and time string from one timezone to another.

    Parameters:
    - dt_str (str): The date and time as a string.
    - from_tz (str): The source timezone (e.g., 'America/New_York').
    - to_tz (str): The target timezone (e.g., 'Europe/London').
    - dt_format (str): The format of the input date string.

    Returns:
    - str: The converted date and time in the target timezone as a formatted string.
    """
    # Step 1: Parse the string into a naive datetime object
    naive_dt = datetime.strptime(dt_str, dt_format)

    # Step 2: Attach the source timezone to the datetime object
    source_timezone = ZoneInfo(from_tz)
    localized_dt = naive_dt.replace(tzinfo=source_timezone)

    # Step 3: Convert the datetime to the target timezone
    target_timezone = ZoneInfo(to_tz)
    converted_dt = localized_dt.astimezone(target_timezone)

    # Step 4: Format the result for easy reading
    return converted_dt.strftime("%Y-%m-%d %H:%M %Z%z")


if __name__ == "__main__":
    print("--- World Timezone Converter ---")

    # Example 1: New York to Tokyo
    # 2:30 PM on December 25th in New York
    time_str = "2023-12-25 14:30"
    source = "America/New_York"
    target = "Asia/Tokyo"

    result = convert_timezone(time_str, source, target)

    print(f"\nOriginal ({source}): {time_str}")
    print(f"Converted ({target}): {result}")

    # Example 2: London to Los Angeles
    time_str_2 = "2023-06-15 09:00"
    source_2 = "Europe/London"
    target_2 = "America/Los_Angeles"

    result_2 = convert_timezone(time_str_2, source_2, target_2)

    print(f"\nOriginal ({source_2}): {time_str_2}")
    print(f"Converted ({target_2}): {result_2}")
