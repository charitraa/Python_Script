"""
This script removes duplicate lines from a text file.
It reads an input file, identifies unique lines (based on their content after stripping
leading/trailing whitespace), and writes these unique lines to a new output file.

Lines are considered duplicates if they are identical after stripping
any leading or trailing whitespace characters (including spaces, tabs, and newline characters).
The original line (including its original whitespace and newline character) is preserved
when written to the output file if its stripped version is unique.

Usage:
1. Run the script directly without arguments for a self-contained demonstration.
2. Run from the command line:
   python your_script_name.py <input_file_path>
   python your_script_name.py <input_file_path> -o <output_file_path>
"""

import argparse
import os

def remove_duplicate_lines(input_filepath, output_filepath=None):
    """
    Reads an input file, removes duplicate lines, and writes the unique lines to an output file.

    Lines are considered duplicates if their content, after stripping leading/trailing
    whitespace, is identical. The original line content (including its whitespace)
    is preserved for unique lines.

    Args:
        input_filepath (str): The path to the input text file.
        output_filepath (str, optional): The path for the output file.
                                         If None, a default name will be generated
                                         (e.g., 'input.txt' becomes 'input_unique.txt').
    """
    seen_lines_stripped = set()  # A set to store stripped versions of lines already encountered
    unique_lines_original = []   # A list to store the original unique lines (with their whitespace)

    # Determine the output file path if not explicitly provided
    if output_filepath is None:
        # Split the input file path into base name and extension
        base_name, extension = os.path.splitext(input_filepath)
        # Construct the default output filename by appending '_unique'
        output_filepath = f"{base_name}_unique{extension}"

    print(f"Processing '{input_filepath}'...")

    try:
        # Open the input file for reading. Using 'utf-8' encoding for broad compatibility.
        with open(input_filepath, 'r', encoding='utf-8') as infile:
            for line in infile:
                # Strip leading/trailing whitespace (including the newline character)
                # This ensures that "  Hello  \n" and "Hello" are treated as the same.
                stripped_line = line.strip()

                # If the stripped version of the line has not been seen before
                if stripped_line not in seen_lines_stripped:
                    # Add the stripped line to our set of seen lines
                    seen_lines_stripped.add(stripped_line)
                    # Add the original line (including its whitespace and newline)
                    # to our list of unique lines to be written
                    unique_lines_original.append(line)
    except FileNotFoundError:
        print(f"Error: Input file '{input_filepath}' not found.")
        return
    except IOError as e:
        print(f"Error reading input file '{input_filepath}': {e}")
        return
    except Exception as e:
        print(f"An unexpected error occurred while reading '{input_filepath}': {e}")
        return

    # Check if any unique lines were found
    if not unique_lines_original:
        print(f"No unique lines found in '{input_filepath}' or file was empty.")
        # If the input file existed but was empty or only contained duplicates,
        # we might still want to create an empty output file or inform the user.
        # For this script, we'll proceed to create an empty file.

    try:
        # Open the output file for writing. Using 'w' mode will create the file
        # if it doesn't exist, or overwrite it if it does.
        with open(output_filepath, 'w', encoding='utf-8') as outfile:
            for line in unique_lines_original:
                outfile.write(line) # Write the original line, preserving its format

        print(f"Successfully removed duplicate lines.")
        print(f"Unique lines (total: {len(unique_lines_original)}) written to '{output_filepath}'.")
    except IOError as e:
        print(f"Error writing output file '{output_filepath}': {e}")
    except Exception as e:
        print(f"An unexpected error occurred while writing '{output_filepath}': {e}")


if __name__ == "__main__":
    # Set up argument parsing for command-line usage
    parser = argparse.ArgumentParser(
        description="Removes duplicate lines from a text file, creating a new file with unique lines. "
                    "Lines are considered duplicates if they are identical after stripping leading/trailing whitespace. "
                    "Run without arguments for a demonstration."
    )
    # Make input_file argument optional so the demonstration can run if no arguments are provided
    parser.add_argument(
        "input_file",
        nargs="?",  # '?' means 0 or 1 argument
        help="Path to the input text file. If not provided, a demonstration will run."
    )
    parser.add_argument(
        "-o", "--output_file",
        help="Optional: Path to the output file. If not provided, a new file "
             "will be created with '_unique' appended to the input filename "
             "(e.g., 'input.txt' becomes 'input_unique.txt')."
    )

    args = parser.parse_args()

    # If an input file is provided via command line, execute the main logic
    if args.input_file:
        remove_duplicate_lines(args.input_file, args.output_file)
    else:
        # If no input file is provided, run a self-contained demonstration
        print("--- Running self-contained demonstration ---")
        print("This script helps you clean up text files by removing redundant lines.")
        print("Lines like '  Hello  ' and 'Hello' are treated as the same due to whitespace stripping.")
        print("A new file will be created with '_unique' suffix by default, or with a specified output name.")

        # --- Demonstration Setup ---
        demo_input_file = "demo_text_with_duplicates.txt"
        demo_output_default = "demo_text_with_duplicates_unique.txt"
        demo_output_custom = "cleaned_data.txt"
        
        # 1. Create a dummy input file for the demonstration
        print(f"\nCreating a demo input file: '{demo_input_file}'")
        dummy_content = [
            "Header line",
            "Data entry 1",
            "Data entry 2",
            "Data entry 1",          # Duplicate
            "  Data entry 1  ",      # Duplicate after stripping whitespace
            "Data Entry 3",          # Different case, so not a duplicate of "Data entry 3"
            "data entry 3",          # Different case, so not a duplicate of "Data Entry 3"
            "Data entry 2",          # Duplicate
            "",                      # Empty line
            " ",                     # Empty line after stripping
            "",                      # Duplicate empty line
            "Footer line",
            "Footer line"            # Duplicate
        ]
        with open(demo_input_file, "w", encoding='utf-8') as f:
            for line in dummy_content:
                f.write(line + "\n")

        print(f"Content of '{demo_input_file}':")
        with open(demo_input_file, "r", encoding='utf-8') as f:
            print(f.read().strip())

        # 2. Run the remover using the default output file name
        print(f"\n--- Scenario 1: Using default output file name ---")
        remove_duplicate_lines(demo_input_file)
        print(f"Check the output file '{demo_output_default}' for unique lines.")
        if os.path.exists(demo_output_default):
            print(f"Content of '{demo_output_default}':")
            with open(demo_output_default, "r", encoding='utf-8') as f:
                print(f.read().strip())

        # 3. Run the remover specifying a custom output file name
        print(f"\n--- Scenario 2: Specifying a custom output file name ---")
        remove_duplicate_lines(demo_input_file, demo_output_custom)
        print(f"Check the output file '{demo_output_custom}' for unique lines.")
        if os.path.exists(demo_output_custom):
            print(f"Content of '{demo_output_custom}':")
            with open(demo_output_custom, "r", encoding='utf-8') as f:
                print(f.read().strip())

        # 4. Demonstrate error handling for a non-existent input file
        print("\n--- Scenario 3: Error handling for a non-existent input file ---")
        remove_duplicate_lines("non_existent_file.txt")

        # --- Clean up created demo files ---
        print("\n--- Cleaning up demonstration files ---")
        files_to_clean = [demo_input_file, demo_output_default, demo_output_custom]
        for f_path in files_to_clean:
            if os.path.exists(f_path):
                os.remove(f_path)
                print(f"Removed '{f_path}'")
            else:
                print(f"'{f_path}' not found, skipping cleanup.")

        print("\n--- Demonstration complete ---")
        print("\nTo use this script manually from your terminal, try these commands:")
        print(f"  python {os.path.basename(__file__)} my_log_file.txt")
        print(f"  python {os.path.basename(__file__)} my_data.csv -o cleaned_data.csv")
