def main():
    sentence = "the quick brown fox jumps over the lazy dog the end"
    words = sentence.split(" ")
    print(words)
    print(len(words))
    theCounter = 0
    
    for word in words:
        if word == "the":
            theCounter+=1

    print(theCounter)
    
    foxPosition = sentence.find("fox")
    if foxPosition:
        print(foxPosition)

    newsentence = sentence.replace("the", "a")
    print(newsentence)

main()