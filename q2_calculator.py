def run():
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        print("\nResults:")
        print(f"{a} + {b} = {a+b}")
        print(f"{a} - {b} = {a-b}")
        print(f"{a} * {b} = {a*b}")
        print(f"{a} / {b} = {round(a/b,2) if b!=0 else 'Undefined'}")
        print(f"{a} % {b} = {a%b if b!=0 else 'Undefined'}")
        print(f"{a} ^ {b} = {a**b}")
    except:
        print("Invalid input!")