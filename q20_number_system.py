def factorial(n):
    if n < 0: return None
    f = 1
    for i in range(1, n+1):
        f *= i
    return f

def is_prime(n):
    if n <= 1: return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

def sum_of_digits(n):
    return sum(int(d) for d in str(abs(n)))

def reverse_number(n):
    return int(str(n)[::-1])

def is_armstrong(n):
    power = len(str(n))
    return n == sum(int(d)**power for d in str(n))

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def lcm(a, b):
    return (a*b)//gcd(a, b)

def is_perfect_number(n):
    return sum(i for i in range(1, n) if n % i == 0) == n

def run():
    while True:
        print("\n1.Factorial 2.Prime 3.Fibonacci 4.SumDigits 5.Reverse")
        print("6.Armstrong 7.GCD 8.LCM 9.Perfect 10.Exit")

        ch = input("Enter choice: ")

        if ch == "10":
            break

        if ch == "1":
            print(factorial(int(input("Enter n: "))))
        elif ch == "2":
            print(is_prime(int(input("Enter n: "))))
        elif ch == "3":
            print(fibonacci(int(input("Enter n: "))))
        elif ch == "4":
            print(sum_of_digits(int(input("Enter n: "))))
        elif ch == "5":
            print(reverse_number(int(input("Enter n: "))))
        elif ch == "6":
            print(is_armstrong(int(input("Enter n: "))))
        elif ch == "7":
            a = int(input("Enter a: "))
            b = int(input("Enter b: "))
            print(gcd(a, b))
        elif ch == "8":
            a = int(input("Enter a: "))
            b = int(input("Enter b: "))
            print(lcm(a, b))
        elif ch == "9":
            print(is_perfect_number(int(input("Enter n: "))))
        else:
            print("Invalid choice!")