#Print a multiplication table for a number the user enters.

def CreateMultiplicationTable(userInput):
    for multiplier in range(1,11): #first ten multiples
        result = multiplier * userInput
        print(f"{userInput} x {multiplier} = {result}")

def main():
    while True:
        try:
            number = int(input("Enter a number for a multiplication table: "))
            CreateMultiplicationTable(number)
        except ValueError:
            print("Please enter a valid integer number!")
        else:
            break

main()
