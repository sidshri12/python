from datetime import date
from pathlib import Path
import json

currentFolder = Path(__file__).parent
targetInfoPath = currentFolder / "data.txt"

def store_attempt(victoryStatus, guessesUsed, word, definition):
    Date = date.today().isoformat() #converts to DD-MM-YY string.
    
    AttemptInfo = {
        "Status" : victoryStatus,
        "GuessesUsed" : guessesUsed,
        "Word" : word,
        "Definition" : definition,
        "Date" : Date
    }
    AttemptInfoInText = json.dumps(AttemptInfo, indent=4)

    with open(targetInfoPath, "a", encoding="utf-8") as dataFile:
        dataFile.write(AttemptInfoInText)