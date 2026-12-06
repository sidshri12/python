from pathlib import Path

datatxt = Path(__file__).parent.parent/"data.txt"

def add_note_to_data(note):
    with open(datatxt, "a", encoding="utf-8") as file:
        file.write(note + "\n")