import re

textA = "Too  many  spaces  here" #should be "Too many spaces here"
textB = "Call 0412345678 or 0498765432" #should be call ####.. or ###...
textC = "I have 3 cats and 12 fish" #double every number

def doubleStringNumber(m):
    return str(int(m.group()) * 2)

def compareResult(letter, og, new):
    print(f"Original text {letter}: {og}")
    print(f"Fixed text {letter}: {new}")
    print()

def main():
    resultA = re.sub(r"\s+", " ", textA) # find every whitespace. Replace with single whitespace: " ", on textA
    compareResult("A", textA, resultA)

    resultB, count = re.subn(r"\d", "#", textB)
    compareResult("B", textB, resultB)
    print("Amount of replacements:", count)

    resultC = re.sub(r"\d", doubleStringNumber, textC)
    compareResult("C", textC, resultC)
    
main()