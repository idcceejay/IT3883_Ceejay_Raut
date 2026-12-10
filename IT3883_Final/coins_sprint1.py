# Program Name: coins_sprint1.py
# Course: IT3883/Section 01
# Student Name: Ceejay Raut
# Assignment Number: Final Project
# Due Date: 12/10/2026
# Purpose: 1. Converts a pseudo-English sentence describing coins into a dollar amount.
# Resources: Claude (debugging hints, comment cleanup), Turbo AI (learning), GitHub (code snippets for arguments and parameters)

# value of each coin in cents. Working in cents avoids decimal rounding problems.
COIN_VALUES = {
    "penny": 1, "pennies": 1,
    "nickel": 5, "nickels": 5,
    "dime": 10, "dimes": 10,
    "quarter": 25, "quarters": 25,
}


def convert(sentence):
    """Take a sentence like '1 penny and 2 nickels' and return '0.11'."""
    total_cents = 0
    # split the sentence on the word "and" to get each "quantity coin" pair
    parts = sentence.split(" and ")
    for part in parts:
        quantity, coin = part.split()                  # e.g. "2", "nickels"
        total_cents += int(quantity) * COIN_VALUES[coin]
    # convert cents to dollars and always show 2 decimal places
    return f"{total_cents / 100:.2f}"

#test cases
def main():
    sentence = input("Enter the coins: ")
    print(convert(sentence))


if __name__ == "__main__":
    main()