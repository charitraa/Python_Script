"""
A simple, beginner-friendly Countdown Timer with a sound alert.
Uses only Python's built-in standard library (cross-platform using `winsound` on Windows 
and the system bell `\a` on macOS/Linux).
"""

import time
import sys
import platform

def play_alert_sound():
    """Plays a sound alert when the countdown reaches zero."""
    # Check the operating system to choose the best sound method
    current_os = platform.system()
    
    print("\nTime's up! BEEP!")
    
    # Try playing a sound depending on the OS
    try:
        if current_os == "Windows":
            import winsound
            # Frequency (Hz), Duration (milliseconds)
            winsound.Beep(1000, 1000)
        else:
            # For macOS and Linux, the ASCII bell character triggers the system sound
            for _ in range(3):
                sys.stdout.write('\a')
                sys.stdout.flush()
                time.sleep(0.5)
    except Exception:
        # Fallback if audio fails entirely
        print("\a")

def countdown_timer(total_seconds):
    """
    Counts down from the given number of seconds, displaying 
    the remaining time in minutes and seconds format.
    """
    print(f"Timer started for {total_seconds} seconds...\n")
    
    try:
        while total_seconds > 0:
            # Calculate minutes and remaining seconds
            minutes, seconds = divmod(total_seconds, 60)
            
            # Format the time as MM:SS with leading zeros
            time_format = f"{minutes:02d}:{seconds:02d}"
            
            # \r returns the cursor to the start of the line so the timer overwrites itself
            sys.stdout.write(f"\rTime remaining: {time_format}")
            sys.stdout.flush()
            
            # Wait for exactly 1 second
            time.sleep(1)
            
            # Decrement the total time
            total_seconds -= 1
            
        # Clear the line and trigger the alert
        sys.stdout.write("\rTime remaining: 00:00\n")
        play_alert_sound()
        
    except KeyboardInterrupt:
        # Gracefully handle if the user stops the timer with Ctrl+C
        print("\n\nTimer was manually stopped.")

if __name__ == "__main__":
    # Example usage: Run a 10-second countdown
    # You can change this number to any duration you like (e.g., 300 for 5 minutes)
    test_seconds = 10
    
    print("--- Python Countdown Timer ---")
    countdown_timer(test_seconds)
