"""
World Time Zone Meeting Planner

This script allows users to find a suitable meeting time across different 
world time zones. It takes a base time in one time zone (e.g., local time) 
and converts it to multiple target time zones, while filtering for standard 
working hours (9 AM to 5 PM) in those target zones.

Dependencies:
Python 3.9+ (uses zoneinfo from the standard library)
"""

from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

def convert_time(base_time_str, base_timezone, target_timezones):
    """
    Converts a given date and time from a base timezone to multiple target timezones.
    
    Args:
        base_time_str (str): Date and time in 'YYYY-MM-DD HH:MM' format.
        base_timezone (str): IANA timezone string for the base time (e.g., 'America/New_York').
        target_timezones (list of str): List of IANA timezone strings to convert into.
        
    Returns:
        dict: A dictionary mapping each target timezone to its converted datetime object.
    """
    try:
        # Parse the input string into a naive datetime object
        naive_dt = datetime.strptime(base_time_str, "%Y-%m-%d %H:%M")
        
        # Attach the base timezone to the datetime object
        base_dt = naive_dt.replace(tzinfo=ZoneInfo(base_timezone))
    except ZoneInfoNotFoundError as e:
        print(f"Error: Timezone not found -> {e}")
        return {}
    except ValueError as e:
        print(f"Error: Incorrect date format -> {e}")
        return {}

    converted_times = {}
    
    # Convert the base datetime to each target timezone
    for tz_str in target_timezones:
        try:
            target_tz = ZoneInfo(tz_str)
            target_dt = base_dt.astimezone(target_tz)
            converted_times[tz_str] = target_dt
        except ZoneInfoNotFoundError:
            print(f"Warning: Target timezone '{tz_str}' not found. Skipping.")
            
    return converted_times


def find_meeting_windows(base_date_str, base_timezone, target_timezones, work_start=9, work_end=17):
    """
    Scans a 24-hour period in 1-hour increments to find times where ALL 
    target timezones fall within standard working hours.
    
    Args:
        base_date_str (str): Date in 'YYYY-MM-DD' format.
        base_timezone (str): IANA timezone string for the base location.
        target_timezones (list of str): List of IANA timezones to check.
        work_start (int): Earliest acceptable hour (24-hour format). Default is 9.
        work_end (int): Latest acceptable hour (24-hour format). Default is 17.
    """
    print(f"\n--- Searching for mutually convenient meeting windows on {base_date_str} ---")
    print(f"Working hours criteria: {work_start}:00 to {work_end}:00 local time in all regions.\n")
    
    suitable_slots_found = 0

    # Iterate through every hour of the specified day (0 to 23)
    for hour in range(24):
        time_str = f"{base_date_str} {hour:02d}:00"
        conversions = convert_time(time_str, base_timezone, target_timezones)
        
        if not conversions:
            continue
            
        all_within_working_hours = True
        
        # Check if the converted time falls within work hours for every target zone
        for tz, dt in conversions.items():
            if not (work_start <= dt.hour < work_end):
                all_within_working_hours = False
                break
                
        # Also check the base timezone's working hours
        base_dt = conversions.get(base_timezone)
        if base_dt and not (work_start <= base_dt.hour < work_end):
            all_within_working_hours = False

        if all_within_working_hours:
            suitable_slots_found += 1
            print(f"Match #{suitable_slots_found}:")
            for tz, dt in conversions.items():
                print(f"  - {tz}: {dt.strftime('%Y-%m-%d %H:%M (%Z)')}")
            print("-" * 40)

    if suitable_slots_found == 0:
        print("No times found where ALL participants are within standard working hours.")
    else:
        print(f"Total suitable meeting slots found: {suitable_slots_found}")


if __name__ == "__main__":
    # Define the participants' time zones
    # Using official IANA time zone database identifiers
    my_timezone = "America/New_York"
    colleagues_timezones = [
        "America/New_York",
        "Europe/London",
        "Asia/Tokyo",
        "Australia/Sydney"
    ]

    # Example 1: Check a specific meeting time
    print("=== 1. Specific Time Conversion ===")
    sample_time = "2023-11-15 14:30"
    results = convert_time(sample_time, my_timezone, colleagues_timezones)
    
    print(f"Base Time ({my_timezone}): {sample_time}\nConverts to:")
    for tz, dt in results.items():
        print(f"  {tz.pad(20) if hasattr(str, 'pad') else tz}: {dt.strftime('%Y-%m-%d %H:%M %Z')}")

    # Example 2: Find a mutually agreeable meeting window across time zones
    print("\n=== 2. Automated Meeting Planner ===")
    meeting_date = "2023-11-15"
    find_meeting_windows(meeting_date, my_timezone, colleagues_timezones)
