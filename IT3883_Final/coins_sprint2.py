# Program Name: coins_sprint2.py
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
    """Take a sentence like '1 penny and 2 nickels' and return '0.11',
    or a message starting with 'Error' if the sentence is not valid."""
    # lowercase and split on any whitespace so "2 Quarters" or extra spaces work
    words = sentence.lower().split()

    # valid sentence is: number coin (and number coin)...
    # so it always has 2, 5, 8, ... words
    if len(words) < 2 or (len(words) - 2) % 3 != 0:
        return "Error: use the format '<number> <coin> and <number> <coin>'"

    total_cents = 0
    # step through the words 3 at a time: number, coin, "and"
    for i in range(0, len(words), 3):
        quantity = words[i]
        coin = words[i + 1]

        # every 3rd word after a pair must be "and"
        if i + 2 < len(words) and words[i + 2] != "and":
            return f"Error: expected 'and' but found '{words[i + 2]}'"

        # quantity must be a whole number that is 0 or more
        if not quantity.isdigit():
            return f"Error: '{quantity}' is not a valid numeral"

        # coin must be one we know about
        if coin not in COIN_VALUES:
            return f"Error: '{coin}' is not a valid coin"

        total_cents += int(quantity) * COIN_VALUES[coin]

    # convert cents to dollars and always show 2 decimal places
    return f"{total_cents / 100:.2f}"


def main():
    print("Enter coins like '1 penny and 2 nickels'. Type quit to exit.")
    while True:
        sentence = input("Enter the coins: ")
        if sentence.strip().lower() == "quit":
            break
        print(convert(sentence))


if __name__ == "__main__":
    main()