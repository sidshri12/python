def calculate_damage(base, multiplier = 1, armor = 0):
    rawDmg = base * multiplier
    return(max(0, rawDmg - armor)) #• Subtracts the armor from the raw_dmg, then picks whichever number is larger between that result and 0 so it's never negative.

def main():
    print(calculate_damage(50))
    print(calculate_damage(50, multiplier=2))
    print(calculate_damage(50, armor=80)) #key takeaway is that u can position where the parameter is!!

main()