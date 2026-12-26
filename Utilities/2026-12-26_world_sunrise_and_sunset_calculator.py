"""
World Sunrise and Sunset Calculator

This script calculates the approximate sunrise and sunset times for any 
location on Earth given its latitude, longitude, and a specific date. 
It uses standard astronomical algorithms (equation of time and solar declination) 
and is implemented using only Python's built-in datetime and math libraries.
"""

from datetime import datetime, timezone, timedelta
import math


def calculate_solar_times(latitude, longitude, target_date=None):
    """
    Calculate sunrise and sunset UTC times for a given latitude, longitude, and date.
    
    Parameters:
    - latitude (float): Latitude in decimal degrees (-90 to 90).
    - longitude (float): Longitude in decimal degrees (-180 to 180).
    - target_date (datetime.date): The date for calculation. Defaults to today (UTC).
    
    Returns:
    - dict: Contains 'sunrise', 'sunset', and status messages.
    """
    if target_date is None:
        target_date = datetime.now(timezone.utc).date()

    # 1. Find the day of the year (N)
    day_of_year = target_date.timetuple().tm_yday

    # 2. Convert longitude to hour value and calculate approximate time
    # Longitude in hours (15 degrees per hour, west is negative)
    long_hour = longitude / 15.0

    # Approximate time (in days) for sunrise and sunset
    # Sunrise is roughly 6 AM (0.25 days), Sunset is roughly 6 PM (0.75 days)
    t_rise = day_of_year + ((6 - long_hour) / 24.0)
    t_set = day_of_year + ((18 - long_hour) / 24.0)

    def compute_event(t, is_sunrise=True):
        # 3. Calculate the Sun's mean anomaly (M) in radians
        # Formula: 0.9856 * t - 3.289
        m = (0.9856 * t) - 3.289
        m_rad = math.radians(m)

        # 4. Calculate the Sun's true longitude (L) in radians
        # L = M + 1.916 * sin(M) + 0.020 * sin(2*M) + 282.634 (plus adjustments)
        l = m + (1.916 * math.sin(m_rad)) + (0.020 * math.sin(2 * m_rad)) + 282.634
        # Normalize L to [0, 360)
        l = l % 360
        l_rad = math.radians(l)

        # 5. Calculate the Sun's right ascension (RA) in hours
        # RA = atan(0.91747 * tan(L)) converted to hours
        ra = math.degrees(math.atan(0.91747 * math.tan(l_rad))) / 15.0
        # Right ascension needs to be in the same quadrant as L
        l_quadrant = (math.floor(l / 90)) * 90
        ra_quadrant = (math.floor(ra / 90)) * 90
        ra = ra + (l_quadrant - ra_quadrant) / 15.0
        # Normalize RA to [0, 24)
        ra = ra % 24

        # 6. Calculate the Sun's declination (sin_dec and cos_dec)
        sin_dec = 0.39782 * math.sin(l_rad)
        cos_dec = math.cos(math.asin(sin_dec))

        # 7. Calculate the Sun's local hour angle (H)
        # Standard zenith for sunrise/sunset is 90.833 degrees (accounting for refraction and solar disc size)
        zenith = math.radians(90.833)
        lat_rad = math.radians(latitude)

        cos_h = (math.cos(zenith) - (math.sin(lat_rad) * sin_dec)) / (math.cos(lat_rad) * cos_dec)

        # Check for polar day or polar night
        if cos_h > 1.0:
            return "Polar Night"  # Sun never rises
        if cos_h < -1.0:
            return "Midnight Sun" # Sun never sets

        # Finish calculating H for sunrise or sunset
        if is_sunrise:
            h = 360 - math.degrees(math.acos(cos_h))
        else:
            h = math.degrees(math.acos(cos_h))
        
        h = h / 15.0 # Convert degrees to hours

        # 8. Calculate local mean time of rising/setting
        # T = H + RA - (0.06571 * t) - 6.622
        local_t = h + ra - (0.06571 * t) - 6.622

        # 9. Adjust back to UTC
        ut = local_t - long_hour
        # Normalize UT to [0, 24)
        ut = ut % 24

        return ut

    utc_rise = compute_event(t_rise, is_sunrise=True)
    utc_set = compute_event(t_set, is_sunrise=False)

    def hours_to_time_string(decimal_hours):
        if isinstance(decimal_hours, str):
            return decimal_hours # Handles "Polar Night" / "Midnight Sun"
        
        # Convert decimal hours to hours, minutes, seconds
        total_seconds = int(decimal_hours * 3600)
        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60
        seconds = total_seconds % 60
        
        # Handle hour overflow safely within 24 hours
        hours = hours % 24
        
        return f"{hours:02d}:{minutes:02d}:{seconds:02d} UTC"

    return {
        "date": target_date.isoformat(),
        "sunrise": hours_to_time_string(utc_rise),
        "sunset": hours_to_time_string(utc_set)
    }


if __name__ == "__main__":
    # Example usage: Calculate sunrise and sunset for a few famous cities today.
    
    locations = {
        "New York City, USA": {"lat": 40.7128, "lon": -74.0060},
        "Tokyo, Japan": {"lat": 35.6762, "lon": 139.6503},
        "Reykjavik, Iceland": {"lat": 64.1466, "lon": -21.9426},
        "Sydney, Australia": {"lat": -33.8688, "lon": 151.2093}
    }

    print("=" * 60)
    print(f"{'WORLD SUNRISE AND SUNSET CALCULATOR':^60}")
    print("=" * 60)
    print(f"Calculation Date (UTC): {datetime.now(timezone.utc).date()}")
    print("-" * 60)

    for city, coords in locations.items():
        result = calculate_solar_times(coords["lat"], coords["lon"])
        print(f"City: {city}")
        print(f"  Latitude: {coords['lat']}, Longitude: {coords['lon']}")
        print(f"  Sunrise:  {result['sunrise']}")
        print(f"  Sunset:   {result['sunset']}")
        print("-" * 60)
