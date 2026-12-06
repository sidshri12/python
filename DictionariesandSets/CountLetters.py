def main():
    word = "banana"
    counts = {}
    
    for letter in word:
        if not letter in counts:
            counts[letter] = 1
        else:
            counts[letter] += 1
    
    #now print only the most frequently appearing letter:
    values = counts.values()
    maxValue = max(values)
    for letter, freq in counts.items():
        if freq == maxValue:
            print(letter)
    
main()
