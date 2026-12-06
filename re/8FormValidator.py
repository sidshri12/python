import re
patterns = {
    "studentId": r"s(\d{7})",
    "mobile" : r"04(\d{8})",
    "email" : r"[\w]+@[\w]+\.[\w]+", #means any letters before @, letters between @ and ., and any letters after dot = email.
}

def validate(field, value): #field could be smt like email, value would be a literal email.
    pattern = patterns[field]
    if not pattern:
        return False
    FullMatchValidate = re.fullmatch(pattern, value)
    if FullMatchValidate == None:
        return False
    else:
        return True

def check_password(pw): #pass: J2abcdef fail: aoijdw
    pwRules = {
        "At least 8 characters" : r".{8}",
        "At least one digit" : r"\d",
        "At least one capital letter" : r"[A-Z]" 
    }

    AllPassed = True
    for description, rule in pwRules.items():
        if re.search(rule, pw):
            print("Passed:", description)
        else:
            print("Failed:", description)
            AllPassed = False

    return AllPassed


def main():
    email1 = input("Enter an email: ")
    print("Validation:", validate("email", email1))
    studentId = input("Enter a student id: ")
    print("Validation:", validate("studentId", studentId))
    password = input("Enter a password: ")
    validPass = check_password(password)
    print("Password is:", validPass)

    text = "Price is $5.00 (approx.)"
    print(re.search(r"[$]5.00", text).group())

main()    