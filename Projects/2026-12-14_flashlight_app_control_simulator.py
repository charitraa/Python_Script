"""
Flashlight App Control Simulator

This script simulates the control system of a smartphone flashlight application.
It demonstrates object-oriented programming concepts (classes, encapsulation),
state management, input validation, and simple command-line interaction.
"""


class FlashlightSimulator:
    """Simulates a smartphone flashlight with brightness levels,

    strobe mode, and battery simulation.
    """

    MAX_BRIGHTNESS = 5  # Maximum brightness level
    MIN_BRIGHTNESS = 0  # Off

    def __init__(self, initial_battery=100):
        self._brightness = self.MIN_BRIGHTNESS
        self._is_strobe_active = False
        self._battery_level = float(initial_battery)

    @property
    def brightness(self):
        """Get the current brightness level."""
        return self._brightness

    @property
    def battery_level(self):
        """Get the current battery percentage."""
        return self._battery_level

    @property
    def is_on(self):
        """Check if the flashlight is currently emitting light."""
        return self._brightness > 0 or self._is_strobe_active

    def turn_on(self, level=3):
        """Turn on the flashlight at a specific brightness level (1-5)."""
        if self._battery_level <= 0:
            print("Cannot turn on: Battery is depleted!")
            return

        # Ensure the level is within valid bounds
        if level < 1:
            level = 1
        elif level > self.MAX_BRIGHTNESS:
            level = self.MAX_BRIGHTNESS

        self._is_strobe_active = False  # Normal light cancels strobe
        self._brightness = level
        print(f"Flashlight turned ON at brightness level {self._brightness}.")

    def turn_off(self):
        """Turn off the flashlight and any active modes."""
        self._brightness = self.MIN_BRIGHTNESS
        self._is_strobe_active = False
        print("Flashlight turned OFF.")

    def set_brightness(self, level):
        """Adjust the brightness level of an already active light."""
        if not self.is_on and level > 0:
            self.turn_on(level)
            return

        if level == 0:
            self.turn_off()
            return

        if self.MIN_BRIGHTNESS < level <= self.MAX_BRIGHTNESS:
            self._brightness = level
            self._is_strobe_active = False
            print(f"Brightness adjusted to level {self._brightness}.")
        else:
            print(f"Invalid level. Must be between 1 and {self.MAX_BRIGHTNESS}.")

    def toggle_strobe(self):
        """Activate the emergency strobe (blinking) mode."""
        if self._battery_level <= 0:
            print("Cannot activate strobe: Battery is depleted!")
            return

        self._is_strobe_active = not self._is_strobe_active
        if self._is_strobe_active:
            self._brightness = 0  # Strobe overrides steady brightness
            print("Strobe mode ACTIVATED (Blink-blink-blink!).")
        else:
            print("Strobe mode DEACTIVATED.")

    def consume_battery(self, amount):
        """Simulate battery drain based on usage."""
        if self._battery_level <= 0:
            return

        self._battery_level -= amount
        if self._battery_level <= 0:
            self._battery_level = 0.0
            self.turn_off()
            print("WARNING: Battery died! Flashlight automatically turned off.")

    def get_status(self):
        """Return a formatted string representing the current state."""
        status = "ON (Steady)" if self._brightness > 0 else "OFF"
        if self._is_strobe_active:
            status = "ON (Strobe)"

        return (
            f"--- Flashlight Status ---\n"
            f"State: {status}\n"
            f"Brightness: {self._brightness}/{self.MAX_BRIGHTNESS}\n"
            f"Battery: {self._battery_level:.1f}%\n"
            f"-------------------------"
        )


if __name__ == "__main__":
    # Create a flashlight instance with 15% battery for testing drain
    my_flashlight = FlashlightSimulator(initial_battery=15.0)

    print("Initial State:")
    print(my_flashlight.get_status())
    print()

    # Turn on the flashlight
    my_flashlight.turn_on(level=2)
    my_flashlight.consume_battery(5.0)  
    print(my_flashlight.get_status())
    print()

    # Increase brightness
    my_flashlight.set_brightness(5)
    print()

    # Switch to strobe mode
    my_flashlight.toggle_strobe()
    print()

    # Simulate heavy usage draining the remaining battery
    print("Simulating heavy battery drain...")
    my_flashlight.consume_battery(10.0)
    print(my_flashlight.get_status())
    print()

    # Try to use it while dead
    my_flashlight.turn_on(level=3)
