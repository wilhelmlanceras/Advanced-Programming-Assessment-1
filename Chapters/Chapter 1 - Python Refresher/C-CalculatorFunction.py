# calculator functions
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Cannot divide by zero"

def modulus(a, b):
    if b != 0:
        return a % b
    else:
        return "Cannot do modulus by zero"

# main loop
while True:
    # menu
    print("\nCalculator Menu:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Modulus")

    choice = input("Choose operation (1-5): ")

    # get numbers
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    # calculate
    if choice == "1":
        print("Result:", add(num1, num2))
    elif choice == "2":
        print("Result:", subtract(num1, num2))
    elif choice == "3":
        print("Result:", multiply(num1, num2))
    elif choice == "4":
        print("Result:", divide(num1, num2))
    elif choice == "5":
        print("Result:", modulus(num1, num2))
    else:
        print("Invalid choice!")

    # ask to continue
    while True:
        again = input("Do you want to calculate again? (y/n): ").upper()
        if again in ["Y", "N"]:
            break
        print("Invalid input! Please enter Y or N.")

    if again == "N":
        break

print("Thanks for using the calculator!")