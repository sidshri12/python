import re

textA = "apple, banana;cherry , grape ,,;;;,;,; chocolate" 
#Expected: ['apple', 'banana', 'cherry', 'grape', 'chocolate']

textB =  "Hello there! How are you? I am fine. Thanks"
#Split into sentences, using ., ! and ? as the separators. 
#Remove any empty items from the result. 
#Print each sentence on its own numbered line. 

def main():
    splitpatternA = r"\s*[,;]+\s*" #any whitespace left (or not). commas or semicolons, any combination. any whitespace on right (or not)
    splitA = re.split(splitpatternA, textA)
    print(splitA)

    splitPatternB = r"\s*[!?.]+\s*"
    splitB = re.split(splitPatternB, textB)
    for line in splitB:
        print(line)

main()

