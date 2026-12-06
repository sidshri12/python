#Print a right-triangle of stars with n rows.
#*
#**
#***
#****
#*****

def GenerateTriangle(n):
    for i in range(1, n+1):
        print('*' * i)
        

def main():
    while True:
        try:
            n = int(input("Enter number of rows: "))
        except ValueError:
            print("Please enter a valid integer!")
        else:
            break
    GenerateTriangle(n)

main()