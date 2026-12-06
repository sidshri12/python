import re
list = [
    "Order 66 shipped",
    "66 shipped",
    "2026",
    "20266",
]
def main():
    for element in list:
        #Anywhere in the string
        AnywhereNum = re.search(r"\d+", element)
        if AnywhereNum: print(f"{element} -> anywhere: {AnywhereNum.group()}")
        else: print("No match for anywhere")
        #Only at the start of the string 
        StartNum = re.match(r"\d+", element)
        if StartNum: print(f"{element} -> start: {StartNum.group()}") 
        else: print("No match for start")
        #The entire string must be exactly 4 digits 
        FourDigitNumber = re.fullmatch(r"\d{4}", element)
        if FourDigitNumber: print(f"{element} -> four digit number: {FourDigitNumber.group()}")
        else: print("No match for 4 digit number")
        print()

if __name__ == "__main__":
    main()