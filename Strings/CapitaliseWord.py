#Capitalize the first letter of every word without using .title().

def CapitaliseSentence(sentence):
    SentenceList = sentence.split(" ") #["hello"], ["and"]
    SentenceListLength = len(SentenceList) 
    CapitalisedSentenceList = []

    for i in range(0, SentenceListLength, 1):
        word = SentenceList[i]
        firstLetter = word[0]
        newWord = ""
        if firstLetter.islower() == True:
            newWord = firstLetter.upper() + word[1:]
        CapitalisedSentenceList.append(newWord)

    print(" ".join(CapitalisedSentenceList))  

def main():
    sentence = input("Enter a sentence: ")
    CapitaliseSentence(sentence)

main()