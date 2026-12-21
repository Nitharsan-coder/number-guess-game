import random
def hard():
    actual=random.randint(1,100)
    chances=5
    while chances!=0:
        print(f"You have {chances} attempts remaining to guess the number ")
        guess=int(input("Make a guess:"))
        if(guess>actual):
            print("Too high\nGuess again")
        elif(guess<actual):
            print("Too low\nGuess again")
        else:
            print(f"You got it!The answer was {guess}")
            break
        chances-=1
    if chances==0:
        print(f"You've run out of guesses.The answer was {actual}")

