"""
Random Quote Generator

A beginner-friendly Python script that stores a collection of quotes
and displays a randomly selected quote to the user. It also allows
the user to add their own quotes to the collection.
"""

import random

# A list of initial quotes, where each quote is stored as a dictionary
# containing the text of the quote and the author.
QUOTES = [
    {
        "text": "The greatest glory in living lies not in never falling, but in rising every time we fall.",
        "author": "Nelson Mandela"
    },
    {
        "text": "The way to get started is to quit talking and begin doing.",
        "author": "Walt Disney"
    },
    {
        "text": "Your time is limited, so don't waste it living someone else's life.",
        "author": "Steve Jobs"
    },
    {
        "text": "If life were predictable it would cease to be life, and be without flavor.",
        "author": "Eleanor Roosevelt"
    },
    {
        "text": "If you look at what you have in life, you'll always have more.",
        "author": "Oprah Winfrey"
    }
]


def display_random_quote(quote_list):
    """Picks a random quote from the list and prints it nicely."""
    if not quote_list:
        print("No quotes available!")
        return

    # random.choice() selects a random item from a sequence
    selected_quote = random.choice(quote_list)
    
    print("\n" + "~" * 50)
    print(f'"{selected_quote["text"]}"')
    print(f"— {selected_quote['author']}")
    print("~" * 50 + "\n")


def add_quote(quote_list):
    """Prompts the user to enter a new quote and author, then adds it to the list."""
    print("\n--- Add a New Quote ---")
    new_text = input("Enter the quote text: ").strip()
    new_author = input("Enter the author's name: ").strip()

    # Basic validation to ensure inputs are not empty
    if new_text and new_author:
        new_quote = {"text": new_text, "author": new_author}
        quote_list.append(new_quote)
        print(f"Success! Added quote by {new_author}.")
    else:
        print("Error: Both text and author are required to add a quote.")


def main():
    """Main program loop for the Random Quote Generator."""
    print("Welcome to the Random Quote Generator!")

    while True:
        print("\nOptions:")
        print("1. Get a random quote")
        print("2. Add a new quote")
        print("3. Exit")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            display_random_quote(QUOTES)
        elif choice == "2":
            add_quote(QUOTES)
        elif choice == "3":
            print("\nThank you for using Random Quote Generator. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
