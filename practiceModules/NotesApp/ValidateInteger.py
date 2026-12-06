def validate_integer(msg):
    while True:
        try:
            number = int(input(msg))
            return(number)
        except ValueError:
            print("Please enter a valid integer!")