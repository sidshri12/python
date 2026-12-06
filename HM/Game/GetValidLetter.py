def get_valid_letter(msg): #wha tif they input a blank space
    while True:
        inp = input(msg).strip().lower()
    
        if len(inp) == 1 and inp.isalpha(): #this is a single letter guess
            return (inp, "letter")
        if inp:
            return (inp, "word")

        print("Please enter a letter or word guess!")
        continue
        

