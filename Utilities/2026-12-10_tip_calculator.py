"""
Tip Calculator Script

A beginner-friendly practical script to calculate the tip amount and 
total bill, with the option to split the total among multiple people.
Uses only the Python standard library.
"""


def calculate_bill():
    print("Welcome to the Tip Calculator!")

    # Get the total bill amount from the user
    # Using a while loop to ensure valid numeric input
    while True:
        try:
            bill_amount = float(input("What was the total bill amount? $"))
            if bill_amount < 0:
                print("Bill amount cannot be negative. Please try again.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a valid number for the bill amount.")

    # Get the desired tip percentage
    while True:
        try:
            tip_percentage = float(input("What percentage tip would you like to give? (e.g., 10, 15, 20): "))
            if tip_percentage < 0:
                print("Tip percentage cannot be negative. Please try again.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a valid number for the tip percentage.")

    # Get the number of people sharing the bill
    while True:
        try:
            num_people = int(input("How many people are splitting the bill? "))
            if num_people <= 0:
                print("Number of people must be at least 1. Please try again.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a whole number for the number of people.")

    # Perform calculations
    tip_amount = bill_amount * (tip_percentage / 100)
    total_bill = bill_amount + tip_amount
    amount_per_person = total_bill / num_people

    # Display the results formatted to 2 decimal places
    print("\n" + "=" * 30)
    print("------- BILL SUMMARY -------")
    print(f"Total Bill:          ${bill_amount:.2f}")
    print(f"Tip ({tip_percentage}%):        ${tip_amount:.2f}")
    print(f"Grand Total:         ${total_bill:.2f}")
    print(f"Split between {num_people} person(s):")
    print(f"Amount per person:   ${amount_per_person:.2f}")
    print("=" * 30)


if __name__ == "__main__":
    calculate_bill()
