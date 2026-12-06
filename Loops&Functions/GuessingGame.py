#Guessing game: pick a random number 1 to 100 with random.randint, and loop until the user guesses it, giving “higher/lower” hints.
import random

def CompareGuessToRandom(guess, randomNumber):
    if guess == randomNumber:
        print("You guessed correctly!")
        return True
    elif guess < randomNumber:
        print("The random number is higher!") 
        return False
    elif guess > randomNumber:
        print("The random number is lower!") 
        return False

def main():
    randomNumber = random.randint(1, 100)

    while True:
        try:
            guess = int(input("Guess the number from 1-100! "))
        except ValueError:
            print("Please enter an integer value!")
        else: #no error has been raised
            if CompareGuessToRandom(guess, randomNumber) == False:
                continue
            else:
                break

main()
    
