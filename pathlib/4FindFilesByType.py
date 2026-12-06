from pathlib import Path

def main():
    MainFolder = Path.cwd()
    FilesByTypeFolder = MainFolder / "FilesByTypeFolder"
    FilesByTypeFolder.mkdir(exist_ok=True)
    Text1 = Make_Text(FilesByTypeFolder / "Text1.txt", "hi")
    Text2 = Make_Text(FilesByTypeFolder / "Text2.txt", "hi2") 
    
    Subfolder = FilesByTypeFolder / "Subfolder"
    Subfolder.mkdir(exist_ok=True)
    Text3 = Make_Text(Subfolder / "Text3.txt", "hi3")
    
    ListOfMainTxtFiles = list(FilesByTypeFolder.glob("*.txt"))
    ListOfAllTxtFiles =  list(FilesByTypeFolder.rglob("*.txt")) #LISTTT!!

    print("Number of txt files in main:", len(ListOfMainTxtFiles))
    print("Number of txt files in all:", len(ListOfAllTxtFiles))

def Make_Text(path, msg):
    newPath = path
    newPath.write_text(msg)
    return newPath

main()