"""
World Time Zone Difference Calculator

This script allows users to check the current time in different world cities
and calculate the time difference between them using Python's built-in
standard libraries (datetime and zoneinfo).

Requirements: Python 3.9 or newer.
"""

from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


def get_current_time_in_zone(zone_name: str) -> datetime:
    """Returns the current datetime object for a given IANA time zone name."""
    try:
        zone = ZoneInfo(zone_name)
        return datetime.now(zone)
    except ZoneInfoNotFoundError:
        raise ValueError(f"Time zone '{zone_name}' was not found.")


def calculate_time_difference(source_zone: str, target_zone: str) -> float:
    """Calculates the time difference in hours between two time zones

    based on the current offset from UTC.
    """
    time_source = get_current_time_in_zone(source_zone)
    time_target = get_current_time_in_zone(target_zone)

    # utcoffset() returns a timedelta object representing the offset from UTC
    offset_source = time_source.utcoffset()
    offset_target = time_target.utcoffset()

    # Calculate the difference in seconds and convert to hours
    diff_seconds = (offset_target - offset_source).total_seconds()
    diff_hours = diff_seconds / 3600

    return diff_hours


def display_zone_info(zone_name: str):
    """Prints the current time and UTC offset for a specified time zone."""
    try:
        current_time = get_current_time_in_zone(zone_name)
        # Format the datetime nicely
        time_string = current_time.strftime("%Y-%m-%d %H:%M:%S %Z%z")
        print(f"Time in {zone_name}: {time_string}")
    except ValueError as e:
        print(e)


if __name__ == "__main__":
    print("--- World Time Zone Difference Calculator ---")

    # Define a couple of example time zones
    # (Using standard IANA time zone database names)
    home_zone = "America/New_York"
    destination_zone = "Europe/Tokyo"

    print(f"\n1. Checking current times:")
    display_zone_info(home_zone)
    display_zone_info(destination_zone)

    print(f"\n2. Calculating time difference:")
    try:
        hours_diff = calculate_time_difference(home_zone, destination_zone)

        # Format the output based on whether it's ahead or behind
        if hours_diff > 0:
            print(
                f"{destination_zone} is {abs(hours_diff)} hours ahead of {home_zone}."
            )
        elif hours_diff < 0:
            print(
                f"{destination_zone} is {abs(hours_diff)} hours behind {home_zone}."
            )
        else:
            print(f"{destination_zone} is in the same time zone as {home_zone}.")

    except ValueError as e:
        print(e)

    print("\n--- Example Completed ---")
