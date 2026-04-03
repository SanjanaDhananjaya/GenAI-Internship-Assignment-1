import random

def run():
    while True:
        number = random.randint(1, 100)
        attempts = 7

        while attempts > 0:
            guess = int(input("Enter guess (1-100): "))

            if guess == number:
                print("Correct! You won!")
                break
            elif guess > number:
                print("Too high!")
            else:
                print("Too low!")

            attempts -= 1
            print("Attempts left:", attempts)

        if attempts == 0:
            print("You lost! Number was:", number)

        again = input("Play again? (y/n): ").lower()
        if again != "y":
            break