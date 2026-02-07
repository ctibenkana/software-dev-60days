# Day 5: Guess the Number Game (Loops)
import random

secret = random.randint(1,20)
attempts =0

print(" Guessing Game")
print(" I have selected a number between 1 and 20.")

while True:
    guess_text = input("Enter your guess: ").strip()

    # Validating input
    if not guess_text.isdigit():
        print("please enter a whole number (e.g., 7).")
        continue
    guess = int(guess_text)
    attempts += 1

    # Validating range
    if guess < 1 or guess > 20:
        print("Your guess must be between 1 and 20.")
        continue

    if guess < secret:
        print("Too low! ")
    elif guess > secret:
        print("Too high! ")
    else:
        print(f"Correct! The number was {secret}.")
        print(f"You guessed it in {attempts} attempts.")
        print("I have enjoyed the game.")
        break
    


