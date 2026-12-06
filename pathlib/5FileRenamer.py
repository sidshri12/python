from pathlib import Path    

MainFolder = Path.cwd()
PathlibFolder = MainFolder / "pathlib"
notesTxt = PathlibFolder / "Notes.txt"

if notesTxt.exists() == False:
    notesTxt.write_text("this is for 5filerenamer")
    print("Created a Notes.txt")

NewPath = notesTxt.with_suffix(".md")
print("New path:", NewPath.name)
notesTxt.rename(NewPath)

NextPath = NewPath.with_name("final_notes.md")
NewPath.rename(NextPath) #need to use the newpath, not the "notestxt" path as that path no longer exists as it was renamed to newpath.

print("Old name: ", NewPath.exists())
print("New name: ", NextPath.exists())