# -----------------------------------
# A) MODULAR CALCULATOR

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero."
    return a / b


def calculator():
    print("\n=== MODULAR CALCULATOR ===")

    while True:
        num1 = get_float("Enter first number: ")
        num2 = get_float("Enter second number: ")
        op = input("Enter operation (+, -, *, /) or 'exit' to quit: ")

        if op == "exit":
            break

        if op == "+":
            result = add(num1, num2)
        elif op == "-":
            result = subtract(num1, num2)
        elif op == "*":
            result = multiply(num1, num2)
        elif op == "/":
            result = divide(num1, num2)
        else:
            print("Invalid operation.\n")
            continue

        print(f"Result: {round(result, 2)}\n")


# -----------------------------------
# B) UNIT CONVERTER

def km_to_miles(km):
    return km * 0.621371

def miles_to_km(miles):
    return miles / 0.621371

def c_to_f(c):
    return (c * 9/5) + 32

def f_to_c(f):
    return (f - 32) * 5/9


def unit_converter():
    print("\n=== UNIT CONVERTER ===")
    print("1. Kilometres → Miles")
    print("2. Miles → Kilometres")
    print("3. Celsius → Fahrenheit")
    print("4. Fahrenheit → Celsius")
    print("5. Exit")

    while True:
        choice = input("\nChoose an option (1–5): ")

        if choice == "1":
            km = get_float("Enter km: ")
            print(f"= {km_to_miles(km):.1f} miles")
        elif choice == "2":
            miles = get_float("Enter miles: ")
            print(f"= {miles_to_km(miles):.1f} km")
        elif choice == "3":
            c = get_float("Enter °C: ")
            print(f"= {c_to_f(c):.1f} °F")
        elif choice == "4":
            f = get_float("Enter °F: ")
            print(f"= {f_to_c(f):.1f} °C")
        elif choice == "5":
            break
        else:
            print("Invalid selection.")


# -----------------------------------
# C) VALIDATION FUNCTIONS

def is_float(value):
    """Checks if a string can be converted to float."""
    try:
        float(value)
        return True
    except ValueError:
        return False


def get_float(prompt):
    """Repeatedly prompts user until a valid float is entered."""
    attempts = 0
    while True:
        value = input(prompt)
        if is_float(value):
            return float(value)
        attempts += 1
        print("Invalid input. Please enter a number.")
        print(f"Attempts so far: {attempts}")


# -----------------------------------
# MAIN MENU

def main():
    while True:
        print("\n=== MAIN MENU ===")
        print("1. Calculator")
        print("2. Unit Converter")
        print("3. Quit")

        option = input("\nChoose an option: ")

        if option == "1":
            calculator()
        elif option == "2":
            unit_converter()
        elif option == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.\n")


main()

