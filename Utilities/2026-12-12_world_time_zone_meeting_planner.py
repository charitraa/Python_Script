"""
World Time Zone Meeting Planner

This script helps you find mutually convenient meeting times across different
time zones. It allows you to specify a base time in one time zone and check
what time it corresponds to in multiple target time zones, while highlighting
which hours fall within normal working hours (e.g., 9 AM to 5 PM).

Requires only Python's standard library, utilizing `zoneinfo` (Python 3.9+).
"""

from datetime import datetime
from zoneinfo import ZoneInfo


def print_meeting_planner(
    base_time_str: str,
    base_timezone: str,
    target_timezones: list[str],
    work_start: int = 9,
    work_end: int = 17,
):
    """Prints a schedule comparison across multiple time zones for a given base time.

    :param base_time_str: Time in 'YYYY-MM-DD HH:MM' format.
    :param base_timezone: IANA time zone name for the base city (e.g.,
    'America/New_York').
    :param target_timezones: List of IANA time zone names to compare against.
    :param work_start: Start of standard working hours (24-hour format).
    :param work_end: End of standard working hours (24-hour format).
    """
    # Parse the input string into a naive datetime object
    try:
        naive_dt = datetime.strptime(base_time_str, "%Y-%m-%d %H:%M")
    except ValueError as e:
        print(f"Error parsing date: {e}. Please use 'YYYY-MM-DD HH:MM' format.")
        return

    # Attach the base time zone to the datetime object
    try:
        base_tz = ZoneInfo(base_timezone)
        base_dt = naive_dt.replace(tzinfo=base_tz)
    except Exception as e:
        print(f"Invalid base time zone '{base_timezone}': {e}")
        return

    print("=" * 65)
    print(f" WORLD MEETING PLANNER")
    print(f" Base Time: {base_dt.strftime('%A, %Y-%m-%d %H:%M')} ({base_timezone})")
    print("=" * 65)
    print(f"{'Time Zone':<30} | {'Local Time':<18} | {'Status'}")
    print("-" * 65)

    # Display the base zone first
    print(f"{base_timezone:<30} | {base_dt.strftime('%Y-%m-%d %H:%M'):<18} | (Base)")

    # Iterate through all target time zones and convert the time
    for tz_name in target_timezones:
        try:
            target_tz = ZoneInfo(tz_name)
            # Convert base datetime to the target time zone
            target_dt = base_dt.astimezone(target_tz)

            # Check if the meeting falls within standard working hours
            hour = target_dt.hour
            if work_start <= hour < work_end:
                status = "[OK] Working Hours"
            else:
                status = "[!] Outside Working Hours"

            print(
                f"{tz_name:<30} | {target_dt.strftime('%Y-%m-%d %H:%M'):<18} | {status}"
            )

        except Exception as e:
            print(f"{tz_name:<30} | Error: {e}")

    print("=" * 65)


if __name__ == "__main__":
    # Example usage: Plan a meeting originating from New York
    # at 2023-11-15 14:30 (2:30 PM)

    meeting_time = "2023-11-15 14:30"
    origin_tz = "America/New_York"

    # List of participants' time zones around the world
    colleague_timezones = [
        "Europe/London",
        "Europe/Paris",
        "Asia/Tokyo",
        "Australia/Sydney",
        "US/Pacific",
    ]

    print_meeting_planner(
        base_time_str=meeting_time,
        base_timezone=origin_tz,
        target_timezones=colleague_timezones,
    )
