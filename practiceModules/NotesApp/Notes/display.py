from .storage import notes

def show_notes():
    for note in notes:
        index = notes.index(note)
        print(f"Note {index+1}: {note}")

