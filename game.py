import random

secret_number = random.randint(1, 10)
guess = int(input("Guess a number between 1 and 10: "))

if guess == secret_number:
    print("Wow! You won! 🎉")
else:
    print(f"Oops! The number was {secret_number}. Try again!")
