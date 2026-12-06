import re

text = "Bought 3 apples for $12 and 15 pears for $30."

def main():
    listOfallNumbers = re.findall(r"\d+", text)
    print(listOfallNumbers)
    print("Sum:", sum_from_list(listOfallNumbers))
    listOfPrices = re.findall(r"\$\d+", text)
    print(listOfPrices)
    #Print each number along with where it starts and ends in the text. 

    for match in re.finditer(r"\d+", text):
        number = match.group()
        spanTuple = match.span()
        print(f"{number} appears between {spanTuple}")

def sum_from_list(list):
    sum = 0 
    for element in list:
        num = int(element)
        sum += num

    return sum


if __name__ == "__main__":
    main()