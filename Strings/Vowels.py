#Count the vowels in a string.
vowels = ['a', 'e', 'i', 'o', 'u']

def countVowels(string):
    numberOfVowels = 0
    for char in string:
        for vowel in vowels:
            if char == vowel:
                numberOfVowels += 1

    return numberOfVowels

def main():
    string = input("Enter a string: ")

    print(f"Number of vowels in '{string}' = {countVowels(string)}")

main()
    