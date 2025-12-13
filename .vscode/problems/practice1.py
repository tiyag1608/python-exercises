import random

num = str(random.randint(100, 999))
print("Guess the 3-digit number! You have 10 tries\n")

for i in range(1, 11):
    guess = input(f"Try {i}/10: ")

    if not guess.isdigit() or len(guess) != 3:
        print("Enter a valid 3-digit number\n")
        continue

    if guess == num:
        print(f"Correct! You guessed it in {i} tries")
        break

    elif sorted(guess) == sorted(num):
        print("All digits are correct but in different positions\n")

    elif int(guess) > int(num):
        print("Too high\n")

    else:
        print("Too low\n")

else:
    print(f"Out of tries! The number was {num}")

