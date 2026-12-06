def CleanUpString(string):
    print('hi')

def main():
    while True:
        try:
            emailAddress = input("Enter a valid email address (must contain '@', and '.com'): ").strip().lower()
            if not emailAddress.endswith(".com") or "@" not in emailAddress:
                raise ValueError
            AtIndex = emailAddress.find("@")
            ComIndex = emailAddress.find(".com")
            DomainName = emailAddress[AtIndex+1:ComIndex]
            userName = emailAddress[0:AtIndex]
            break
        except ValueError:
            print('Please enter a vaild email address!')

    print(emailAddress)
    print(f"Username: {userName}")
    print(f"Domain name: {DomainName}")

main()