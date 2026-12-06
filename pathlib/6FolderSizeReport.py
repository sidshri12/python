from pathlib import Path

currentFilePath = Path(__file__).parent #pathlib

def main():
    totalSize = 0  
    LargestSize = 0 
    LargestFileName = "" 
    for file in currentFilePath.iterdir():
        if not file.is_file(): continue
        fileSize = file.stat().st_size
        if fileSize > LargestSize: 
            LargestSize = fileSize
            LargestFileName = file.name

        print(f"File name: {file.name}\nFile size: {fileSize}\n")
        totalSize += fileSize

    print("Total size of folder:", totalSize)

    print(f"Largest file: {LargestFileName}\nFile size: {LargestSize}")

main()