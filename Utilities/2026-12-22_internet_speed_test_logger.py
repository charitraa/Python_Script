"""
Internet Speed Test Logger

This script measures your internet connection's download and upload speeds
and logs the results along with a timestamp into a CSV file.

Prerequisite:
    pip install speedtest-cli
"""

import csv
import datetime
import os
import sys

try:
    import speedtest
except ImportError:
    print("Error: The 'speedtest-cli' library is not installed.")
    print("Please install it using: pip install speedtest-cli")
    sys.exit(1)


def log_speed(csv_filename="speed_log.csv"):
    """Runs a speed test, prints the results, and appends them to a CSV file."""
    print("Initializing speed test... Please wait.")
    
    try:
        # Create a Speedtest object
        st = speedtest.Speedtest()
        
        print("Finding best server based on ping...")
        st.get_best_server()
        
        print("Testing download speed...")
        download_speed = st.download() / 1_000_000  # Convert from bits/s to Megabits/s (Mbps)
        
        print("Testing upload speed...")
        upload_speed = st.upload() / 1_000_000  # Convert from bits/s to Megabits/s (Mbps)
        
        ping = st.results.ping
        
        # Get current timestamp
        current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Format speeds to 2 decimal places for neatness
        download_mbps = round(download_speed, 2)
        upload_mbps = round(upload_speed, 2)
        
        # Print results to console
        print("\n--- Test Results ---")
        print(f"Time:     {current_time}")
        print(f"Ping:     {ping} ms")
        print(f"Download: {download_mbps} Mbps")
        print(f"Upload:   {upload_mbps} Mbps")
        print("--------------------")
        
        # Check if file already exists to decide whether to write the header
        file_exists = os.path.exists(csv_filename)
        
        # Open CSV file in append mode ('a')
        with open(csv_filename, mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            
            # If the file is new, write a header row first
            if not file_exists:
                writer.writerow(["Timestamp", "Ping (ms)", "Download (Mbps)", "Upload (Mbps)"])
                
            # Write the data row
            writer.writerow([current_time, ping, download_mbps, upload_mbps])
            
        print(f"Results successfully logged to '{csv_filename}'.")

    except Exception as e:
        print(f"An error occurred during the speed test: {e}")


if __name__ == "__main__":
    print("=== Internet Speed Test Logger ===")
    log_speed()
