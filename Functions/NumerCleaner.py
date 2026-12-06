raw = ["4", "7", "10", "3", "8"]
def cleanNumbers(numberList):
    rawInts = list(map(int, numberList)) #converts each member in iterable list "raw" to an integer whenever possible. list() converts it into a list
    isEven_tinyfunction = lambda number: number%2 == 0
    EvenNumbers = list(filter(isEven_tinyfunction, rawInts)) #filter returns a list of things from an interable that satisfies a condition (returns true). list turns it into a list.
    #double each remaining number
    DoubledNumbers = list(map(lambda number: number * 2, EvenNumbers))

    return(DoubledNumbers)

def main():
    cleanedNumbers = cleanNumbers(raw)
    print(cleanedNumbers)

main()