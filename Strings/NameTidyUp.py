def TidyUpInput(inp):
    return inp.strip().lower().title()

def main():
    name = input("Enter your name: ")
    NewName = TidyUpInput(name)
    lengthOfName = len(NewName)
    print(f"Hello {NewName}, your name has {lengthOfName} characters!")

main()