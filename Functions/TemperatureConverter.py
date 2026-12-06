def TempConv(conversionType, value):
    if conversionType == "c_to_f":
        return ((value * 9/5) + 32)
    elif conversionType == "f_to_c":
        return ((value - 32) * 5/9)
    ...

def main():
    while True:
        try:
            temp = int(input("Enter value: "))
            convType = input("Enter conversion type: ")
            
            if convType not in ("c_to_f", "f_to_c"):
                raise ValueError
            
            print(f"{temp} converts to {TempConv(convType, temp)}")
            break
        except ValueError:
            print("Please enter a valid input!")
        

main()