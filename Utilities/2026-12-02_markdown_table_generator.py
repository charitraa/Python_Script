"""
Markdown Table Generator

This script provides a simple utility to convert a list of lists (representing rows and columns)
into a formatted Markdown table string. It automatically calculates the maximum width of each
column to ensure the Markdown source code is neatly aligned and easy to read.
"""


def generate_markdown_table(headers, rows):
    """
    Generates a Markdown table string from headers and rows.

    Parameters:
    - headers (list of str): The column names.
    - rows (list of list of str): The data rows, where each row is a list of cell values.

    Returns:
    - str: The formatted Markdown table.
    """
    # Combine headers and rows to evaluate the maximum width required for each column
    all_data = [headers] + rows

    # Ensure all rows have the same number of columns as the headers
    num_cols = len(headers)
    for row in rows:
        if len(row) != num_cols:
            raise ValueError(
                "All rows must have the same number of columns as headers."
            )

    # Calculate the maximum width for each column (minimum width of 3 for the markdown dashes: '---')
    col_widths = []
    for col_idx in range(num_cols):
        max_width = max(len(str(row[col_idx])) for row in all_data)
        col_widths.append(max(max_width, 3))

    # Helper function to format a single row with proper padding
    def format_row(row):
        formatted_cells = []
        for i, cell in enumerate(row):
            # Left-align text, padding with spaces to match the column width
            formatted_cells.append(str(cell).ljust(col_widths[i]))
        return "| " + " | ".join(formatted_cells) + " |"

    # Create the header row
    header_line = format_row(headers)

    # Create the separator row using hyphens based on calculated column widths
    separator_cells = ["-" * width for width in col_widths]
    separator_line = "| " + " | ".join(separator_cells) + " |"

    # Create the data rows
    data_lines = [format_row(row) for row in rows]

    # Combine all parts into a single string separated by newlines
    table_lines = [header_line, separator_line] + data_lines
    return "\n".join(table_lines)


if __name__ == "__main__":
    # Define table headers
    table_headers = ["Language", "Type", "Year", "Creator"]

    # Define table rows of data
    table_rows = [
        ["Python", "Interpreted", "1991", "Guido van Rossum"],
        ["C", "Compiled", "1972", "Dennis Ritchie"],
        ["Rust", "Compiled", "2010", "Graydon Hoare"],
    ]

    print("Generated Markdown Table:\n")

    # Generate and print the table
    markdown_output = generate_markdown_table(table_headers, table_rows)
    print(markdown_output)
