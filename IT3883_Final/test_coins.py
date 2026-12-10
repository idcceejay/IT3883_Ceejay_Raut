# Program Name: test_coins.py
# Course: IT3883/Section 01
# Student Name: Ceejay Raut
# Assignment Number: Final Project
# Due Date: 12/10/2026
# Purpose: 1. Runs every test case against both sprints and prints PASS or FAIL.
# Resources: Claude (debugging hints, comment cleanup), Turbo AI (learning), GitHub (code snippets for arguments and parameters)

# Runs every test case against both sprints and prints PASS or FAIL.
import coins_sprint1
import coins_sprint2

# (input, expected output). "Error" means the program should reject the input.
TESTS = [
    ("1 penny and 2 nickels", "0.11"),
    ("4 dimes and 7 quarters", "2.15"),
    ("1 quarter and 3 pennies", "0.28"),
    ("21 pennies and 17 dimes and 52 quarters", "14.91"),
    ("95 dimes and 73 quarters and 22 nickels and 36 pennies", "29.21"),
    ("1 nickel and 17 quarters", "4.30"),
    ("21 nickels and 15 pennies", "1.20"),
    ("1 dime and 1 nickel and 1 penny and 1 quarter", "0.41"),
    # Extra test cases
    ("0 pennies", "0.00"),
    ("4 quarters", "1.00"),
    ("3 Dimes and 2 QUARTERS", "0.80"),
    ("  2 quarters   and 1 dime ", "0.60"),
    ("5 bananas", "Error"),
    ("two dimes", "Error"),
    ("-3 dimes", "Error"),
    ("", "Error"),
    ("3 dimes and", "Error"),
]


def run(module, name):
    print(f"\n===== {name} =====")
    passed = 0
    for sentence, expected in TESTS:
        try:
            actual = module.convert(sentence)
        except Exception as e:
            actual = f"CRASH ({type(e).__name__})"
        if expected == "Error":
            ok = actual.startswith("Error")
        else:
            ok = actual == expected
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'} | {sentence!r} -> {actual} (expected {expected})")
    print(f"{passed}/{len(TESTS)} passed")


run(coins_sprint1, "Sprint 1")
run(coins_sprint2, "Sprint 2")