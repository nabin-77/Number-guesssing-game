import random 
number = random.randint(1,100)
attempts = 0
print("Welcome to the Number Guessing Game!")
print("Guess a number between 1 and 100.")
while True:
    guess = input(" k ho tero guess:")
    attempts += 1
    if not guess.isdigit():
        print("Valid number hal na ")
        continue
    guess = int(guess)
    if guess < 1 or guess > 100:
        print("1 to 100 bich ko hal na  ")
        continue
    if guess < number:
        print(" Vayena   sano number vayo Try again.")
    elif guess > number:
        print("vayena  thulo  number vayo Try again.")
    else:
        print(f"Congratulations! Taile  {attempts} attempts ma milais ")
        break    