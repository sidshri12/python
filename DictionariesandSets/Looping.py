Scores = {
    "sid" : 99,
    "a" : 98,
    "b" : 97,
    "c" : 96
}

def main():
    for name, score in Scores.items():
        if score >= 70:
            print(f"{name} got {score}")

    AllScoresTable = Scores.values()
    sum = 0 
    for value in AllScoresTable:
        sum += value
    amountofValues = len(AllScoresTable)
    print(sum/amountofValues)

main()