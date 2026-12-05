"""
Flashcard Quiz App

A simple, interactive terminal-based flashcard quiz application. 
Users can test their knowledge on predefined Python programming flashcards,
track their score, and review their results.
"""

import random
import time


class FlashcardApp:
    def __init__(self, flashcards):
        """Initializes the app with a dictionary of flashcards (question: answer)."""
        self.flashcards = flashcards
        self.score = 0

    def run_quiz(self):
        """Runs the interactive quiz session."""
        print("=" * 40)
        print("      WELCOME TO THE FLASHCARD QUIZ!     ")
        print("=" * 40)
        print(f"Total flashcards available: {len(self.flashcards)}")
        print("Type your answer and press Enter. (Type 'quit' to exit early)\n")

        # Convert dictionary items to a list so we can shuffle them
        questions = list(self.flashcards.items())
        random.shuffle(questions)

        start_time = time.time()

        for index, (question, correct_answer) in enumerate(questions, 1):
            print(f"Question {index}: {question}")
            user_answer = input("Your answer: ").strip()

            # Allow the user to exit gracefully
            if user_answer.lower() == 'quit':
                print("\nExiting the quiz early...")
                break

            # Case-insensitive comparison for user friendliness
            if user_answer.lower() == correct_answer.lower():
                print(" Correct!\n")
                self.score += 1
            else:
                print(f" Incorrect. The correct answer is: {correct_answer}\n")

        end_time = time.time()
        total_time = round(end_time - start_time, 2)

        self.display_results(len(questions), total_time)

    def display_results(self, total_questions, total_time):
        """Displays the final score and performance summary."""
        print("=" * 40)
        print("              QUIZ RESULTS               ")
        print("=" * 40)
        print(f"Time taken: {total_time} seconds")
        print(f"You got {self.score} out of {total_questions} correct.")
        
        if total_questions > 0:
            percentage = (self.score / total_questions) * 100
            print(f"Score: {percentage:.1f}%")
            
            if percentage == 100:
                print("Outstanding! Python Master!")
            elif percentage >= 70:
                print("Great job! You know your stuff.")
            else:
                print("Keep practicing! You'll get better.")
        print("=" * 40)


if __name__ == "__main__":
    # Define a sample set of Python programming flashcards
    sample_flashcards = {
        "What keyword is used to define a function in Python?": "def",
        "What data type is used to store True or False values?": "boolean",
        "Which symbol is used for single-line comments in Python?": "#",
        "What function is used to get the length of a list or string?": "len",
        "What keyword is used to handle exceptions (error handling)?": "try",
        "How do you start a 'for' loop in Python?": "for"
    }

    # Create an instance of the app and run the quiz
    app = FlashcardApp(sample_flashcards)
    app.run_quiz()
