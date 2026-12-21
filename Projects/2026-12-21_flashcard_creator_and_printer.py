"""
Flashcard Creator and Printer

This script provides a simple, terminal-based flashcard application.
Users can create flashcards with questions and answers, store them in a 
dictionary, view existing cards, practice interactive quizzes, and 
"print" (export) the flashcards to a formatted text file.

Concepts utilized:
- Dictionaries for data storage
- File I/O (reading and writing text files)
- Functions and modular design
- Basic control flow (loops and conditionals)
"""

import os

def create_flashcard(deck):
    """Prompts the user to add a new question and answer to the deck."""
    print("\n--- Create a New Flashcard ---")
    question = input("Enter the question/prompt: ").strip()
    if not question:
        print("Question cannot be empty. Flashcard not created.")
        return
        
    answer = input("Enter the answer: ").strip()
    if not answer:
        print("Answer cannot be empty. Flashcard not created.")
        return
        
    deck[question] = answer
    print(f"Success! Flashcard added.")

def view_flashcards(deck):
    """Displays all current flashcards in the deck."""
    print("\n--- Current Flashcards ---")
    if not deck:
        print("Your deck is currently empty.")
        return
        
    for index, (q, a) in enumerate(deck.items(), 1):
        print(f"{index}. Q: {q}")
        print(f"   A: {a}")
    print("-" * 26)

def practice_deck(deck):
    """Allows the user to quiz themselves using the flashcard deck."""
    print("\n--- Practice Mode ---")
    if not deck:
        print("Your deck is empty. Add some cards before practicing!")
        return
        
    score = 0
    total = len(deck)
    
    for question, answer in deck.items():
        print(f"\nQuestion: {question}")
        user_answer = input("Your answer (or type 'quit' to stop): ").strip()
        
        if user_answer.lower() == 'quit':
            print("Exiting practice mode early.")
            break
            
        # Case-insensitive comparison for user convenience
        if user_answer.lower() == answer.lower():
            print("Correct! Well done.")
            score += 1
        else:
            print(f"Incorrect. The correct answer was: {answer}")
            
    print(f"\nPractice finished! You got {score} out of {total} correct.")

def print_deck_to_file(deck, filename="printable_flashcards.txt"):
    """Exports the flashcards into a nicely formatted text file for printing."""
    if not deck:
        print("\nCannot print: Your deck is empty.")
        return
        
    try:
        with open(filename, "w", encoding="utf-8") as file:
            file.write("=" * 40 + "\n")
            file.write("          MY FLASHCARD DECK          \n")
            file.write("=" * 40 + "\n\n")
            
            for index, (q, a) in enumerate(deck.items(), 1):
                file.write(f"Card #{index}\n")
                file.write(f"Q: {q}\n")
                file.write(f"A: {a}\n")
                file.write("-" * 40 + "\n")
                
        print(f"\nSuccess! Flashcards exported to '{os.path.abspath(filename)}'")
        print("You can now open and print this file from your text editor.")
    except IOError:
        print("\nError: Could not write to file.")

def main():
    """Main function to run the Flashcard Creator and Printer application."""
    # A sample deck to help new users start immediately
    flashcard_deck = {
        "What is the capital of France?": "Paris",
        "What data type is used for true/false values in Python?": "Boolean",
        "Which keyword is used to define a function in Python?": "def"
    }
    
    while True:
        print("\n=== Flashcard Creator and Printer ===")
        print("1. View Flashcards")
        print("2. Create Flashcard")
        print("3. Practice Deck")
        print("4. Print/Export Deck to File")
        print("5. Exit")
        
        choice = input("Choose an option (1-5): ").strip()
        
        if choice == '1':
            view_flashcards(flashcard_deck)
        elif choice == '2':
            create_flashcard(flashcard_deck)
        elif choice == '3':
            practice_deck(flashcard_deck)
        elif choice == '4':
            print_deck_to_file(flashcard_deck)
        elif choice == '5':
            print("\nThank you for using Flashcard Creator and Printer. Goodbye!")
            break
        else:
            print("\nInvalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()
