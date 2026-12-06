"""
A simple, interactive command-line Stopwatch and Lap Timer script.
Uses the standard library `time` and `threading` modules to run a stopwatch
in the background while listening for user commands to start, stop, lap,
reset, and quit.
"""

import sys
import threading
import time


class Stopwatch:

    def __init__(self):
        self.elapsed_time = 0.0
        self.running = False
        self.laps = []
        self._start_time = 0.0
        self._thread = None

    def _run(self):
        """Internal loop that updates the elapsed time while running."""
        while self.running:
            # Calculate time difference from when started, plus any previously accumulated time
            self.elapsed_time = time.time() - self._start_time
            time.sleep(0.01)  # Small sleep to prevent 100% CPU usage

    def start(self):
        """Starts or resumes the stopwatch."""
        if not self.running:
            self.running = True
            # Adjust start time so we don't lose previously elapsed time on resume
            self._start_time = time.time() - self.elapsed_time
            self._thread = threading.Thread(target=self._run, daemon=True)
            self._thread.start()
            print("\n[Stopwatch Started]")

    def stop(self):
        """Pauses the stopwatch."""
        if self.running:
            self.running = False
            if self._thread:
                self._thread.join()
            print("\n[Stopwatch Paused]")

    def lap(self):
        """Records the current elapsed time as a lap."""
        current_time = self.elapsed_time
        self.laps.append(current_time)
        print(
            f"\n[Lap {len(self.laps)}] Recorded: {self.format_time(current_time)}"
        )

    def reset(self):
        """Stops the stopwatch and clears all time and laps."""
        self.stop()
        self.elapsed_time = 0.0
        self.laps.clear()
        print("\n[Stopwatch Reset]")

    @staticmethod
    def format_time(seconds):
        """Formats seconds into MM:SS.ms format."""
        mins = int(seconds // 60)
        secs = int(seconds % 60)
        millis = int((seconds % 1) * 1000)
        return f"{mins:02d}:{secs:02d}.{millis:03d}"

    def display(self):
        """Returns the currently formatted time string."""
        return self.format_time(self.elapsed_time)


def print_menu():
    """Prints the available commands to the console."""
    print("\n--- Stopwatch Menu ---")
    print("  s - Start / Resume")
    print("  p - Pause / Stop")
    print("  l - Record Lap")
    print("  r - Reset")
    print("  v - View Laps")
    print("  q - Quit")
    print("----------------------")


if __name__ == "__main__":
    stopwatch = Stopwatch()

    print("Welcome to the Python Stopwatch and Lap Timer!")
    print_menu()

    try:
        while True:
            # Print the live timer on the same line if it's running
            if stopwatch.running:
                sys.stdout.write(
                    f"\rTime: {stopwatch.display()} (Running...)"
                )
                sys.stdout.flush()
            else:
                sys.stdout.write(f"\rTime: {stopwatch.display()} (Paused)    ")
                sys.stdout.flush()

            # Non-blocking-ish approach: using input() pauses the display loop
            # until the user presses Enter, which is great for interactive CLI apps.
            command = input("\nEnter command (s/p/l/r/v/q): ").strip().lower()

            if command == "s":
                stopwatch.start()
            elif command == "p":
                stopwatch.stop()
            elif command == "l":
                if stopwatch.running:
                    stopwatch.lap()
                else:
                    print(
                        "\n[Error] Cannot record a lap while the stopwatch is paused."
                    )
            elif command == "r":
                stopwatch.reset()
            elif command == "v":
                print("\n--- Recorded Laps ---")
                if not stopwatch.laps:
                    print("No laps recorded yet.")
                else:
                    for i, lap_time in enumerate(stopwatch.laps, 1):
                        print(f"Lap {i}: {stopwatch.format_time(lap_time)}")
                print("---------------------")
            elif command == "q":
                stopwatch.stop()
                print("\nExiting Stopwatch. Goodbye!")
                break
            else:
                print(
                    "\n[Invalid Command] Please enter s, p, l, r, v, or q."
                )

            print_menu()

    except KeyboardInterrupt:
        stopwatch.stop()
        print("\n\nProgram interrupted. Exiting safely. Goodbye!")
