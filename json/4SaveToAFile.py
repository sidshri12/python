import json
from pathlib import Path

booksD = [
    {
        "title": "a",
        "author" : "aa",
        "year" : 2006
    },
    {
        "title": "b",
        "author" : "bb",
        "year" : 2007
    },
    {
        "title": "c",
        "author" : "cc",
        "year" : 2008
    }
]

def main():
   MainFolder = Path.cwd()
   jsonFolder = MainFolder / "json"
   booksjsonfile = jsonFolder / "books.json"
   booksjsonfile.write_text(json.dumps(booksD, indent=4))

main()