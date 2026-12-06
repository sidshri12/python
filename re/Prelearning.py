def ValidEmail(email): #return true if valid, false if invalid.
    #valid emails: have numbers or letters before @ sign, have a domain name (e.g gmail) after @, and have a .'something' at the end.
    inp = email.lower().strip()
    inpLen = len(inp)
    
    if (not "@" in inp) or (not "." in inp): return False
    
    atSymbolindex = inp.index('@')
    dotSymbolindex = inp.index('.')

    if dotSymbolindex < atSymbolindex: return False   #the . must come after the @. And the thing after the dot or @ must NOT be empty.
    user = inp[0:atSymbolindex]
    domain = inp[atSymbolindex+1:dotSymbolindex]
    end = inp[dotSymbolindex+1:inpLen]
    if len(user) == 0 or len(domain) == 0 or len(end) == 0: return False 
    print(f"{user}, {domain}, {end}")
    return True

#should use SPLIT!!! if not doing regex.

def main():
    email = input("Enter a valid email: ")
    if ValidEmail(email):
        print("Valid email.")
    else:
        print("Invalid email.")

main()