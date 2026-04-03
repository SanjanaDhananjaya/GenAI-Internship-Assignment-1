def run():
    try:
        n = int(input("Enter a number: "))

        if n < 0:
            print("Factorial not defined for negative numbers")
            return

        fact = 1
        steps = ""

        for i in range(n, 0, -1):
            fact *= i
            steps += str(i)
            if i != 1:
                steps += " x "

        print(f"{n}! = {steps} = {fact}")

    except:
        print("Invalid input!")