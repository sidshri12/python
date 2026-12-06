while True: #needs to repeat until a valid number comes up
    try: 
        number = int(input("Enter number: "))
    except ValueError:
        print("number is not an integer")
    else:
        break


for i in range(1, number):
    if i%3 == 0 or i%5 == 0:
        print("FizzBuzz")
    else:
        print(i)

