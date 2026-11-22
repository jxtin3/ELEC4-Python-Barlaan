# p6_recursion.py - Recursion Toolkit
# Name: Justine Barlaan
# Section: IV-BSIT B
# Activity Code: P6
# Date: November 22, 2026

# Base case: when n is 0 or 1, the answer is 1 (0! = 1 and 1! = 1)
# Recursive call: factorial(n) calls factorial(n - 1), multiplying n each time
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# Base case: fib(0) = 0 and fib(1) = 1, the first two terms of the sequence
# Recursive call: fibonacci(n) calls fibonacci(n - 1) + fibonacci(n - 2)
def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: when n reaches 0, add nothing and stop (return 0)
# Recursive call: sum_numbers(n) calls sum_numbers(n - 1), adding n each time
def sum_numbers(n):
    if n <= 0:
        return 0
    return n + sum_numbers(n - 1)


# Base case: an empty list means the target is not there (return False),
# or the first item matches the target (return True)
# Recursive call: search() calls itself on items[1:], the rest of the list
def search(items, target):
    if not items:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)


def get_number(prompt):
    # Ask until the user types a valid whole number.
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def show_menu():
    print("\n========== Recursion Toolkit ==========")
    print("1. Factorial")
    print("2. Fibonacci")
    print("3. Sum of Numbers")
    print("4. Recursive Search")
    print("5. Exit")
    print("=======================================")


def main():
    while True:
        show_menu()
        choice = get_number("Enter your choice (1-5): ")

        if choice == 1:
            n = get_number("Enter a number for factorial: ")
            if n < 0:
                print("Please enter a number that is 0 or greater.")
            else:
                print(f"Factorial of {n} is {factorial(n)}")

        elif choice == 2:
            n = get_number("How many terms to show? ")
            if n <= 0:
                print("Please enter a number that is 1 or greater.")
            else:
                # Loop is allowed here (only the menu part);
                # the recursion happens inside fibonacci().
                terms = []
                for i in range(n):
                    terms.append(str(fibonacci(i)))
                print("Fibonacci sequence: " + ", ".join(terms))
                print(f"The {n}th Fibonacci number is {fibonacci(n - 1)}")

        elif choice == 3:
            n = get_number("Enter a number to sum up to: ")
            if n < 1:
                print("Please enter a number that is 1 or greater.")
            else:
                print(f"Sum of 1 to {n} is {sum_numbers(n)}")

        elif choice == 4:
            raw = input("Enter numbers separated by spaces: ").strip()
            items = []
            for piece in raw.split():
                try:
                    items.append(int(piece))
                except ValueError:
                    print(f"Skipped '{piece}' because it is not a number.")
            if not items:
                print("The list is empty.")
            else:
                target = get_number("Enter the number to search for: ")
                if search(items, target):
                    print(f"{target} was found in the list.")
                else:
                    print(f"{target} was not found in the list.")

        elif choice == 5:
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
