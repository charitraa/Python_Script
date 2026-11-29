# pip install PyYAML

import sys
import json
import yaml

"""
yaml_to_json.py

A simple, standalone Python script to convert YAML input from standard input
to JSON output on standard output.

It reads YAML data piped into it or redirected from a file, parses it,
and then prints the equivalent JSON data, pretty-printed with an indent of 2 spaces.

Usage:
  # Pipe YAML content directly:
  echo "name: Alice\\nage: 30\\noccupation: Developer" | python yaml_to_json.py

  # Redirect YAML from a file:
  # (Assuming you have a file named 'input.yaml' with YAML content)
  python yaml_to_json.py < input.yaml

  # Redirect YAML from a file and save JSON to another file:
  python yaml_to_json.py < input.yaml > output.json
"""

def convert_yaml_to_json(yaml_string: str) -> str:
    """
    Converts a YAML string to a pretty-printed JSON string.

    Args:
        yaml_string: The input string containing YAML data.

    Returns:
        A string containing the JSON representation of the YAML data.

    Raises:
        yaml.YAMLError: If the input YAML string is invalid.
        Exception: For other unexpected errors during conversion.
    """
    try:
        # Load YAML data safely. safe_load prevents the execution of arbitrary code
        # from untrusted YAML sources.
        python_data = yaml.safe_load(yaml_string)

        # Dump the Python data structure to a JSON string.
        # indent=2 makes the JSON output human-readable (pretty-printed).
        json_string = json.dumps(python_data, indent=2)
        return json_string
    except yaml.YAMLError as e:
        # Catch specific YAML parsing errors.
        raise ValueError(f"Error parsing YAML: {e}")
    except Exception as e:
        # Catch any other unexpected errors.
        raise Exception(f"An unexpected error occurred: {e}")

def main():
    """
    Main function to read YAML from stdin, convert, and write JSON to stdout.
    Handles errors gracefully by printing to stderr and exiting with a non-zero status.
    """
    # Read all input from stdin. This makes it suitable for piping.
    input_yaml = sys.stdin.read()

    if not input_yaml.strip():
        # If input is empty or just whitespace, print a message and exit.
        sys.stderr.write("No YAML input provided. Please pipe or redirect YAML data.\n")
        sys.exit(1)

    try:
        # Perform the conversion.
        output_json = convert_yaml_to_json(input_yaml)
        # Write the resulting JSON to stdout.
        sys.stdout.write(output_json + "\n")
    except ValueError as e:
        # Handle parsing errors specifically.
        sys.stderr.write(f"Conversion Error: {e}\n")
        sys.exit(1)
    except Exception as e:
        # Handle any other general exceptions.
        sys.stderr.write(f"An unexpected error occurred during conversion: {e}\n")
        sys.exit(1)

if __name__ == "__main__":
    # This block ensures that main() is called only when the script is executed directly.
    # It also provides an example of how to use the script.

    # Example usage (uncomment and run in your terminal):
    #
    # 1. Pipe YAML directly from a string:
    #    echo "name: John Doe\nage: 30\ncities: [New York, London]" | python yaml_to_json.py
    #
    # 2. Redirect from a file (first create an 'input.yaml' file):
    #    # Create a file named 'input.yaml' with the following content:
    #    # ---
    #    # user:
    #    #   id: 12345
    #    #   username: example_user
    #    #   email: user@example.com
    #    # settings:
    #    #   dark_mode: true
    #    #   notifications:
    #    #     email: true
    #    #     sms: false
    #    # hobbies:
    #    #   - reading
    #    #   - hiking
    #    #   - gaming
    #    #
    #    # Then run in your terminal:
    #    # python yaml_to_json.py < input.yaml
    #
    # 3. Redirect from a file and save the output to another file:
    #    # Assuming 'input.yaml' exists as above:
    #    # python yaml_to_json.py < input.yaml > output.json
    #    # You can then view the content of 'output.json'.

    main()
