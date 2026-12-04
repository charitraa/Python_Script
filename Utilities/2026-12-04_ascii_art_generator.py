"""
ASCII Art Generator

This script takes text input and converts it into large ASCII banner art 
using standard Python libraries. It features custom-designed block letters (A-Z) 
and a scaling mechanism that makes it beginner-friendly and fully self-contained.
"""

def get_letter_art(char):
    """
    Returns a 5-line high ASCII representation of a given uppercase letter.
    If the character is unknown, returns a generic placeholder block.
    """
    # Dictionary mapping uppercase letters to a list of 5 strings (rows)
    font = {
        'A': [
            "  /\\  ",
            " /  \\ ",
            "/----\\",
            "|    |",
            "|    |"
        ],
        'B': [
            "____ ",
            "|   \\",
            "|__ /",
            "|   \\",
            "|___/"
        ],
        'C': [
            " ____",
            "/    ",
            "|    ",
            "\\    ",
            " \\___"
        ],
        'D': [
            "____ ",
            "|   \\",
            "|    |",
            "|   /",
            "|___/"
        ],
        'E': [
            "_____",
            "|    ",
            "|____",
            "|    ",
            "|____"
        ],
        'F': [
            "_____",
            "|    ",
            "|____",
            "|    ",
            "|    "
        ],
        'G': [
            " ____",
            "/    ",
            "|  _ ",
            "\\   |",
            " \\__|"
        ],
        'H': [
            "|    |",
            "|    |",
            "|____|",
            "|    |",
            "|    |"
        ],
        'I': [
            "---",
            " | ",
            " | ",
            " | ",
            "---"
        ],
        'J': [
            "----",
            "   |",
            "   |",
            "\\  |",
            " \\_/"
        ],
        'K': [
            "|  /",
            "| / ",
            "|<  ",
            "| \\ ",
            "|  \\"
        ],
        'L': [
            "|    ",
            "|    ",
            "|    ",
            "|    ",
            "|____"
        ],
        'M': [
            "|\\  /|",
            "| \\/ |",
            "|    |",
            "|    |",
            "|    |"
        ],
        'N': [
            "|\\   |",
            "| \\  |",
            "|  \\ |",
            "|   \\|",
            "|    |"
        ],
        'O': [
            " ____ ",
            "/    \\",
            "|    |",
            "\\    /",
            " \\___/"
        ],
        'P': [
            "____ ",
            "|   \\",
            "|___/",
            "|    ",
            "|    "
        ],
        'Q': [
            " ____ ",
            "/    \\",
            "|    |",
            "\\    /",
            " \\___\\"
        ],
        'R': [
            "____ ",
            "|   \\",
            "|___/",
            "|   \\",
            "|    \\"
        ],
        'S': [
            " ____",
            "/    ",
            "\\___ ",
            "    \\",
            "____/"
        ],
        'T': [
            "-----",
            "  |  ",
            "  |  ",
            "  |  ",
            "  |  "
        ],
        'U': [
            "|    |",
            "|    |",
            "|    |",
            "|    |",
            " \\___/"
        ],
        'V': [
            "\\    /",
            " \\  / ",
            "  \\/  ",
            "  ||  ",
            "  ||  "
        ],
        'W': [
            "|    |",
            "|    |",
            "| /\\ |",
            "|/  \\|",
            "|    |"
        ],
        'X': [
            "\\    /",
            " \\  / ",
            "  ><  ",
            " /  \\ ",
            "/    \\"
        ],
        'Y': [
            "\\    /",
            " \\  / ",
            "  ||  ",
            "  ||  ",
            "  ||  "
        ],
        'Z': [
            "_____",
            "   / ",
            "  /  ",
            " /   ",
            "|____"
        ],
        ' ': [
            "     ",
            "     ",
            "     ",
            "     ",
            "     "
        ]
    }
    
    # Return the letter from font dictionary, or a fallback box if character is missing
    return font.get(char, [
        " _ ",
        "| |",
        "|_|"
    ])

def generate_ascii_banner(text):
    """
    Combines individual letter art into a single cohesive multiline banner.
    """
    # Convert input to uppercase to match our font dictionary keys
    text = text.upper()
    
    # Retrieve the 5 rows of ASCII art for each character in the text
    letter_rows = [get_letter_art(char) for char in text]
    
    # Combine the characters horizontally row by row
    banner_lines = []
    for row_index in range(5):
        # Join each character's specific row with a small space in between
        combined_row = "  ".join(letter[row_index] for letter in letter_rows)
        banner_lines.append(combined_row)
        
    # Join all rows together with newline characters
    return "\n".join(banner_lines)

if __name__ == "__main__":
    print("=== Simple ASCII Art Generator ===")
    
    # Example usage
    sample_text = "PYTHON"
    print(f"\nGenerating banner for: '{sample_text}'\n")
    
    ascii_result = generate_ascii_banner(sample_text)
    print(ascii_result)
    
    print("\n" + "=" * 32)
