#Remove duplicates from a list while keeping order.

def RemoveDuplicatesFromList(list): #['hi', '3', 'hi', 'j', '6']
    newList = []
    for item in list:
        if item not in newList:
            newList.append(item)     

    return newList

def main():
    numberOfThingsLeftToInput = 5
    list = []
    while numberOfThingsLeftToInput > 0:
        thing = input(f"Enter something (inputs left: {numberOfThingsLeftToInput}): ")
        list.append(thing)
        numberOfThingsLeftToInput -=1

    print(f"List with duplicates removed: {RemoveDuplicatesFromList(list)}")

main()