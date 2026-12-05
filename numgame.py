import random 
number = random.randint(1,100)
attempts = 0
print("Welcome to the Number Guessing Game!")
print("Guess a number between 1 and 100.")
while True:
    guess = input("Enter your guess: ")
    attempts += 1
    if not guess.isdigit():
        print("Please enter a valid number.")
        continue
    guess = int(guess)
    if guess < 1 or guess > 100:
        print("Your guess is out of bounds. Please guess between 1 and 100.")
        continue
    if guess < number:
        print("Too low! Try again.")
    elif guess > number:
        print("Too high! Try again.")
    else:
        print(f"Congratulations! You've guessed the number {number} in {attempts} attempts.")
         break    