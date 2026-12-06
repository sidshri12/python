#Check if a string is a palindrome (ignore case and spaces).

def DetectPalindrome(string):
    backwardsString = ""
    StringLength = len(string) - 1 #end index of the thing
    for i in range(StringLength, -1, -1):
       backwardsString = backwardsString + string[i]

    if backwardsString == string:
        print("Palindrome")
    else:
        print(backwardsString)

def main():
    string = input("Enter a string: ")
    string = string.lower()
    string = string.strip()

    string = string.replace(" ", "")

    DetectPalindrome(string)

main()