def main():
    string = "programming"
    print(string[0:3]) #first 3 pro
    print(string[-3:]) #last 3 ing
    print(string[3:7])
    reversedString = ""
    
    for i in range(len(string)): 
        index = len(string) - 1 - i #e.g if i = 0, then we start at last index of string.
        reversedString += string[index]

    print(reversedString)

    print("Every second character:")
    for i in range(len(string)): #1 = 2nd, 3 = 4th, 5 = 6th
        if ((i+1)%2 == 0):
            print(string[i])

main()