import json

contacts = []
Options = {
    1 : "Add contact",
    2 : "View contacts",
    3 : "Quit"
}

def addContacts(newContact):
    try:
        with open ("contacts.json", "r") as File:
            contacts = json.load(File)
    except (FileNotFoundError, json.JSONDecodeError):
        contacts = []

    contacts.append(newContact)

    with open ("contacts.json", "w") as contactsJsonFile:
        json.dump(contacts, contactsJsonFile, indent=4)

def showContacts():
    with open("contacts.json", "r") as contactsJsonFile:
        print(json.load(contactsJsonFile))

def main():    
    while True:
        for number, key in Options.items():
            print(f"{number}. {key}")
        try:
            optionChosen = int(input(f"Pick an option from 1 - {len(Options)}: "))
       
        except ValueError:
            print("Please enter a valid number")
            continue

        if optionChosen == 1:
            name = input("Enter name of contact: ")
            addContacts(name)
        elif optionChosen == 2:
            showContacts()
        elif optionChosen == 3:
            print("Exiting...")
            break
        
        else:
            print(f"Pick a number between 1 and {len(Options)}.")

main()