Fruits = {
    "apple" : 3,
    "orange" : 1,
    "banana" :2
}

def main():
    fruit = input("Type the name of the fruit: ").strip().lower()
    QuantityOfThisFruit = Fruits.get(fruit)
    if QuantityOfThisFruit:
        print(QuantityOfThisFruit)
    else:
        print(0)

main()