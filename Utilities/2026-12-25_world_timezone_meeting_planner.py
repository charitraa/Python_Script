"""
World Timezone Meeting Planner

This script allows you to plan meetings across different world timezones by 
converting a proposed meeting time from a local timezone into multiple 
international timezones. It uses only Python's built-in standard library.
"""

from datetime import datetime, time
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


def show_meeting_times(
    base_date: str, base_time: str, base_timezone: str, target_timezones: list
):
    """Converts a base date and time from a source timezone into multiple

    target timezones and prints the results in a readable format.

    Args:
        base_date (str): Date in 'YYYY-MM-DD' format.
        base_time (str): Time in 'HH:MM' format (24-hour).
        base_timezone (str): IANA timezone name (e.g., 'America/New_York').
        target_timezones (list): List of IANA timezone names to convert to.
    """
    print("\n" + "=" * 55)
    print(f"🌍 MEETING PLANNER")
    print("=" * 55)

    try:
        # 1. Validate and load the base timezone
        source_tz = ZoneInfo(base_timezone)

        # 2. Parse the input date and time strings
        parsed_date = datetime.strptime(base_date, "%Y-%m-%d").date()
        parsed_time = datetime.strptime(base_time, "%H:%M").time()

        # 3. Combine into a timezone-aware datetime object
        base_dt = datetime.combine(
            parsed_date, parsed_time, tzinfo=source_tz
        )

    except ZoneInfoNotFoundError as e:
        print(f"Error: Timezone not found -> {e}")
        return
    except ValueError as e:
        print(f"Error: Invalid date or time format -> {e}")
        return

    # Print the reference meeting time
    print(
        f"Base Time: {base_dt.strftime('%A, %B %d, %Y at %H:%M')} ({base_timezone})"
    )
    print("-" * 55)
    print(f"{'Timezone':<25} | {'Local Time':<20} | {'Day':<8}")
    print("-" * 55)

    # 4. Convert and display for each target timezone
    for tz_name in target_timezones:
        try:
            target_tz = ZoneInfo(tz_name)
            converted_dt = base_dt.astimezone(target_tz)

            # Format outputs
            time_str = converted_dt.strftime("%H:%M (%Z)")

            # Check if the meeting falls on a different day (e.g., next day / previous day)
            if converted_dt.date() > base_dt.date():
                day_str = "Next day"
            elif converted_dt.date() < base_dt.date():
                day_str = "Prev day"
            else:
                day_str = "Same day"

            print(f"{tz_name:<25} | {time_str:<20} | {day_str:<8}")

        except ZoneInfoNotFoundError:
            print(f"{tz_name:<25} | {'[Timezone not found]':<20} |")

    print("=" * 55 + "\n")


if __name__ == "__main__":
    # Example Usage:
    # Planning a meeting for June 15, 2024, at 14:30 (2:30 PM) in New York time.

    meeting_date = "2024-06-15"
    meeting_time = "14:30"
    origin_timezone = "America/New_York"

    # A list of global offices/timezones we want to check
    collaboration_timezones = [
        "UTC",
        "Europe/London",
        "Europe/Paris",
        "Asia/Dubai",
        "Asia/Tokyo",
        "Australia/Sydney",
        "America/Los_Angeles",
    ]

    show_meeting_times(
        base_date=meeting_date,
        base_time=meeting_time,
        base_timezone=origin_timezone,
        target_timezones=collaboration_timezones,
    )
