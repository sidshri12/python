from pathlib import Path

WorkingFolder = Path.cwd() #this is a path.
CurrentScript = Path(__file__).resolve() #path(file) gives the path of the file itself, resolve() turns it into a full absolute path.
print(WorkingFolder.name) #gives the current working folder, meaning where the terminal or editor was opened when you ran the program

NewFolder = WorkingFolder / "FOLDERFILEBUILDERpracticeee" #makes the folder path
NewFolder.mkdir(exist_ok=True) #actually makes the directory, existok tells Python not to raise a FileExistsError if the target directory already exists and creates it

HelloTxt = NewFolder / "HelloTxt.txt" #creates a new path, and .txt not nessecary but helpful for readability
HelloTxt.write_text("hello!") #writing in that new text file.


if HelloTxt.exists() == True:
    TextWithin = HelloTxt.read_text()
    print(f"File exists. Heres the content: {TextWithin}")
else:
    print("File does not exist")


