def GiveWordData(list):
    WordData = {}
    for word in list:
        if word in WordData:
            WordData[word]["frequency"] +=1
        else:
            WordData[word] = {
                "frequency" : 1,
                "AmountofAsinWord" : word.count("a")
            }

    return WordData        

def main():
    list = []
    NumberOfInputs = 5
    for i in range(NumberOfInputs):
        inp = input(f"Enter something (inputs left: {NumberOfInputs - i}): ")
        list.append(inp.lower().strip())

    WordDataOfList = GiveWordData(list)

    for word, wordInfo in WordDataOfList.items(): #items gets both the word, and wordInfo value for that specific word.
        wordsFrequency = wordInfo["frequency"]
        wordsAs = wordInfo["AmountofAsinWord"]
        print(f"{word} appears in your list {wordsFrequency} times, and has {wordsAs} number of A's in it")

main()