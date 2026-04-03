def is_prime(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

def run():
    try:
        num = int(input("Enter a number: "))

        if is_prime(num):
            print(f"{num} is PRIME")
        else:
            print(f"{num} is NOT PRIME")

        start = int(input("Enter start range: "))
        end = int(input("Enter end range: "))

        primes = [str(i) for i in range(start, end+1) if is_prime(i)]

        print("Primes:", ", ".join(primes))

    except:
        print("Invalid input!")