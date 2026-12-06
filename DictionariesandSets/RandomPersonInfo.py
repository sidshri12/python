#from a random collection of names and random ages, generate a data profile of a person
import random
NamePool = ["Bob", "Alice", "Maya", "Carlos", "Priya", "Jun", "Justin", "Liam", "Sofia", "Dude"]
AgeLimits = [0,100]
PeopleDataProfile = []

def GenerateRandomPerson():
    AgeLowerLimit = AgeLimits[0]
    AgeUpperLimit = AgeLimits[1]
    RandomAgeChosen = random.randint(AgeLowerLimit, AgeUpperLimit)
    RandomNameChosen = NamePool[random.randint(0, len(NamePool)-1)]

    ThisPerson = {
        "Name" : RandomNameChosen,
        "Age" : RandomAgeChosen
    }
    PeopleDataProfile.append(ThisPerson)

def main():
    while True:
        try:
            NumberOfPpl = int(input("How many people do you want?: "))
        except ValueError:
            print("Please enter a valid number!")
        else:
            break

    for i in range(NumberOfPpl):
        GenerateRandomPerson()
    
    for person in PeopleDataProfile: 
        PersonsName = person["Name"]
        PersonsAge = person["Age"]
        print(f"{PersonsName}, {PersonsAge}")

main()

