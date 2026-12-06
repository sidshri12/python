#Find the second-largest number in a list without using sort.
def FindSecondLargestNumber(list): #[13, 231, 193, 9, 32]    
    print(f"original list: {list}")
    listLength = len(list)
    for i in range(listLength):
        for x in range(i):
            currentNumber = list[x]
            if list[i] < list[x]:
                list[x] = list[i]
                list[i] = currentNumber

    secondLargestIndex = listLength - 2
    return(list[secondLargestIndex])
    
def main():
    list = []
    numbersLeftToInput = 5

    while numbersLeftToInput > 0:
        try:
            CurrentNumber = int(input(f"Enter a number ({numbersLeftToInput} times left): "))
        except ValueError:
            print("Please enter a number!")
        else:
            numbersLeftToInput -= 1
            list.append(CurrentNumber)

    print(f"Second largest number in the list: {FindSecondLargestNumber(list)}")

main()