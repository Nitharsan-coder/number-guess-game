from Easy import easy
from Hard import hard
from Art import logo
print(logo)
print("Welcome to the Number Guessing Game")
print("I'm thiking of a number between 1 and 100")
mode=input("Choose a difficulty.Type 'easy' or 'hard':")
if mode=="easy":
    easy()  
else:
    hard()