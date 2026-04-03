def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b

def divide(a, b):
    if b == 0:
        return "Division by zero error"
    return a / b

def modulus(a, b): return a % b
def power(a, b): return a ** b

def run():
    while True:
        print("\n1.Add 2.Subtract 3.Multiply 4.Divide 5.Modulus 6.Power 7.Exit")
        ch = input("Enter choice: ")

        if ch == "7":
            break

        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if ch == "1":
            print(add(a, b))
        elif ch == "2":
            print(subtract(a, b))
        elif ch == "3":
            print(multiply(a, b))
        elif ch == "4":
            print(divide(a, b))
        elif ch == "5":
            print(modulus(a, b))
        elif ch == "6":
            print(power(a, b))
        else:
            print("Invalid choice!")