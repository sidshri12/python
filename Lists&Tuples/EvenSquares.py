#Given a list of numbers, use a list comprehension to get the squares of the even ones.

def ReturnSquaresOfEven(NumberList):
    even_numbers = [x*x for x in NumberList if x%2 == 0]
    return(even_numbers)

def main():
    NumberList = []
    NumberOfInputs = 5
    for i in range(NumberOfInputs):
        while True:
            try:
                number = int(input(f"Enter a number (Number of inputs left = {NumberOfInputs - i}): "))
            except ValueError:
                print("Please enter a number!")
            else:
                NumberList.append(number)
                break

    print(ReturnSquaresOfEven(NumberList))

main()