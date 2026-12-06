#conditions for a prime number: divisible only by itself and 1. No other factors

def writePrimes(n): #e.g write all the prime numeber until n = 10: 2, 3, 5, 7
    for i in range(1, n+1): #all numbers until 10: 1,2,3,4...
        amountOfFactorsForI = 0
        for x in range(1, i+1): #all numbers until i. e.g i = 5: 
            if i%x==0:
                amountOfFactorsForI +=1
        if amountOfFactorsForI == 2:
            print(f"{i} is a prime number")
            
def main():
    num = int(input("Enter a number: "))
    writePrimes(num)

main()