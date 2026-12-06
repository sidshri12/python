import json

dictionairy = {
    "name" : "egg",
    "age" : 3,
    "life" : 3,
    "level" : 100
}

def main():
    print(json.dumps(dictionairy)) #prints the whole dictionairy as a string in a single line
    print(json.dumps(dictionairy, indent=4)) #makes it more readable
    print(json.dumps(dictionairy, indent=4, sort_keys=True)) #this one sorts the keys alphabetically

main()