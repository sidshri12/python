from pathlib import Path

scriptPy = Path("projects/python/script.py") #description of a location, not the file itself. No "script.py" has been made and wont be after this runs.
print("Name: ", scriptPy.name)
print("Parent: ", scriptPy.parent)
print("Suffix: ", scriptPy.suffix)
print("Parts: ", scriptPy.parts)


NewPath = Path("projects") / "python" / "script.py"
if NewPath == scriptPy: #this makes 2 addresses. Can be useful for if a scriptPy is an address we want, and NewPath is an existing, real file and we wanna compare
    print("equal")
else:
    print("unequal")
