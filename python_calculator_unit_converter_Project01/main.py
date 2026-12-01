def get_number(message):
    """Get a valid number from the user."""
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Invalid input! Please enter a valid number.")


def calculator():
    """Perform one basic arithmetic operation."""
    print("\n--- Basic Calculator ---")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    while True:
        choice = input("Choose operation (1-4): ").strip()
        if choice in ("1", "2", "3", "4"):
            break
        print("Invalid choice! Please enter 1, 2, 3, or 4.")

    num1 = get_number("Enter first number: ")
    num2 = get_number("Enter second number: ")

    if choice == "1":
        result = num1 + num2
    elif choice == "2":
        result = num1 - num2
    elif choice == "3":
        result = num1 * num2
    else:
        if num2 == 0:
            print("Error: Cannot divide by zero.")
            return
        result = num1 / num2

    print(f"Result: {result:g}")


def km_to_miles():
    """Convert kilometers to miles."""
    km = get_number("Enter distance in kilometers: ")
    miles = km * 0.621371
    print(f"{km:g} km = {miles:.2f} miles")


def celsius_to_fahrenheit():
    """Convert Celsius to Fahrenheit."""
    celsius = get_number("Enter temperature in Celsius: ")
    fahrenheit = (celsius * 9 / 5) + 32
    print(f"{celsius:g}°C = {fahrenheit:.2f}°F")


def main():
    """Display the main menu until the user chooses to quit."""
    while True:
        print("\n========== PYTHON TOOLBOX ==========")
        print("1. Basic Calculator")
        print("2. Kilometers to Miles")
        print("3. Celsius to Fahrenheit")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            calculator()
        elif choice == "2":
            km_to_miles()
        elif choice == "3":
            celsius_to_fahrenheit()
        elif choice == "4":
            print("Thank you for using Python Toolbox!")
            break
        else:
            print("Invalid choice! Please select 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
