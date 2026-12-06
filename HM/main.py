from Game import generateRandomWord, get_valid_letter, get_definition_of_word, store_attempt
#make a file noting all wins and losses. Each game played should have: the result, the word, the word's definition, date played, and guesses.

def turnListIntoWord(list):
    word = ""
    for char in list:
        word = word + char

    return word

def main():
    wonRound = False
    Status = "Loss"

    randomWord = generateRandomWord()
    if not randomWord:
        print("Connection error. Please try again.") 
        return

    randomWordLength = len(randomWord)
    revealedLetters = [] #['_', '_', ...]

    for i in range(0, randomWordLength): #making them all underscores to hide the real word. Gives length to plr.
        revealedLetters.append("_")
        
    print('Random word:', turnListIntoWord(revealedLetters))
    MaxGuesses = randomWordLength + 4
    guesses = MaxGuesses
    while guesses > 0:
        guesses -= 1
        GuessedInp, GuessType = get_valid_letter("Input a guess: ")
        if GuessType == "letter":
            for i in range(0, randomWordLength):
                if randomWord[i] == GuessedInp:
                    revealedLetters[i] = GuessedInp
        elif GuessType == "word" and randomWord == GuessedInp:
            wonRound = True
            break
        print(turnListIntoWord(revealedLetters))
        print("Guesses left:", guesses)
    
    definition = get_definition_of_word(randomWord)

    if wonRound == True:
        print(f"Congrats, you guessed correctly. The word was:", randomWord)
        Status = "Win"
    else:
        print("You lost. The word was:", randomWord)
    if definition:
        print(f"The definition of '{randomWord}' is:", definition)

    store_attempt(Status, f"{(MaxGuesses-guesses)}/{MaxGuesses}", randomWord, definition)
main()