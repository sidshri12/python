from pathlib import Path

MainFolder = Path.cwd()
MessyFolder = MainFolder / "messy"
OtherFolder = MessyFolder / "other"
OtherFolder.mkdir(exist_ok=True)

FileTypes = [
    "png",
    "pdf",
    "txt"
]

def main():
    for file in MessyFolder.iterdir():
        if not file.is_file(): continue
        fileExtension = file.suffix.lstrip(".").lower()
        if fileExtension in FileTypes:
            FolderOfThisType = MessyFolder / fileExtension
            FolderOfThisType.mkdir(exist_ok=True)
            TargetPath = FolderOfThisType / file.name
            file.rename(TargetPath)
            print(f"Moved {file.name} to folder: {fileExtension}")
        else:
            TargetPath = OtherFolder / file.name
            file.rename(TargetPath)
            print(f"Moved {file.name} to other")
main()