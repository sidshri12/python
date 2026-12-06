PasswordStrengthParameters = {
    "Length": 8,
    "MinimumDigits" : 1,
    "MinimumUppercase" : 1
}

def main():
    while True:
        try:
            password = input("Enter password: ")
            if len(password) < PasswordStrengthParameters["Length"]:
                raise ValueError
            numOfDigits = 0
            numOfUppercase = 0
            for letter in password:
                if letter.isdigit(): 
                    numOfDigits += 1
                if letter.isupper():
                    numOfUppercase+=1
            if numOfDigits < PasswordStrengthParameters["MinimumDigits"]:
                raise ValueError
            if numOfUppercase < PasswordStrengthParameters["MinimumUppercase"]:
                raise ValueError
            break
        except ValueError:
            print("Please enter a valid password!")
            
    print("strong password")

main()