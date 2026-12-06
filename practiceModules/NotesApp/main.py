from Notes import add_note, show_notes, validate_integer, add_note_to_data
from pathlib import Path #Instead of treating file and folder locations as plain text strings, Path lets you work with them as smart, object-oriented objects

datatxt = Path(__file__).parent/"data.txt"  #Find the file named data.txt located in the exact same folder as this Python script, and save its location as datatxt

def main():
    NumberOfNotes = validate_integer("How many notes do you want to make?: ")
    
    for i in range(NumberOfNotes):
        Note = input(f"Note {i+1}: ")
        add_note(Note)
        add_note_to_data(Note)

    show_notes() #notes made in this session
    #print whats in data.txt

    print(datatxt.read_text()) #alltime data. read_text literally reads the text inside data.txt.
    
main()