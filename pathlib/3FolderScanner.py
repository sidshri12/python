from pathlib import Path    

def main():
    WorkingFolder = Path.cwd()
    FolderScannerPracticeFolder = WorkingFolder / "FolderScannerFolder"
    FolderScannerPracticeFolder.mkdir(exist_ok=True)
    SubFile1 = FolderScannerPracticeFolder / "SubfileOne.txt"
    SubFile1.write_text("this is the first file")
    SubFile2 = FolderScannerPracticeFolder / "SubfileTwo.txt"
    SubFile2.write_text("This is the second file")

    LoopAndPrintFilesWithin(FolderScannerPracticeFolder)

def LoopAndPrintFilesWithin(Folder):
    NumberOfFiles = 0
    NumberOfFolders = 0
    print("Main folder name:", Folder.name)
    
    for file in Folder.iterdir():
        if file.is_file() == True:
            NumberOfFiles +=1
            print("File name:", file.name)
        elif file.is_dir() == True:
            NumberOfFolders +=1
            print("Folder name:", file.name)
        else:
            print("Neither a file, nor a folder")

    print("Number of files:", NumberOfFiles)
    print("Number of folders:", NumberOfFolders)

main()